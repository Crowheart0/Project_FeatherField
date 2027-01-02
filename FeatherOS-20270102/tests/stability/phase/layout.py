"""一次只对已确认的构建解析断点。位置由符号和目标指令确定，不借用上个 ELF 地址。"""
import re
import subprocess
from pathlib import Path
import json

KNOWN=json.loads(Path(__file__).with_name('builds.json').read_text(encoding='utf8'))

def require(condition,detail):
    if not condition:raise ValueError(detail)

def approve(build):
    k=build['kernel.elf']
    require(k in KNOWN and KNOWN[k]==build['feather.gba'],'未登记的内核/卡带组合，停止加载断点')
    return k

def scan(elf):
    def tool(program,*options):
        return subprocess.check_output(['arm-none-eabi-'+program,*options,str(elf)],text=True)
    nm=tool('nm','-S','-t','x','--defined-only')
    def code(symbol):
        rows=re.findall(r'^([0-9a-f]+)\s+([0-9a-f]+)\s+T\s+'+symbol+r'$',nm,re.M)
        require(len(rows)==1,('符号不存在或重复',symbol))
        base,size=map(lambda x:int(x,16),rows[0])
        text=tool('objdump','--disassemble='+symbol)
        entries=re.findall(r'^\s*([0-9a-f]+):\s+([0-9a-f]{8})\s+([^\n]+)',text,re.M)
        seq={int(address,16):(word,operation.strip()) for address,word,operation in entries}
        require(seq and base==min(seq) and max(seq)<base+size and base%4==0,('ARM 符号范围异常',symbol))
        return seq

    bank=code('save_bank_write')
    slot=code('save_slot_write')
    copy=code('memcpy')
    def unique(seq,condition,name):
        found=[pc for pc,(op,text) in seq.items() if condition(pc,op,text)]
        require(len(found)==1,('没有唯一的指令匹配',name))
        return found[0]
    def call(seq):
        return unique(seq,lambda pc,op,text:op.startswith('eb') and
                      re.fullmatch(r'bl\s+0*'+format(min(copy),'x')+r'\s+<memcpy>',text),'复制入口')
    first=unique(bank,lambda pc,op,text:op=='e7803985','清除记录有效字')
    pub=unique(bank,lambda pc,op,text:op=='e7843985' and bank[pc-8][0]=='e5863010'
               and bank[pc+4][0]=='e8bd81f0','校验、发布与返回')
    ret=unique(slot,lambda pc,op,text:op=='e5883000' and slot[pc+4][0]=='e8bd87f0','清回滚标记')
    move=unique(copy,lambda pc,op,text:op=='e5e3c001' and copy[pc-8][0]=='e4d1c001'
                and copy[pc-4][0]=='e1510002' and copy[pc+4][0].startswith('1a'),'逐字节拷贝')
    a,b=call(slot),call(bank)
    require(first<b<pub and b+4 in bank and a+4 in slot and min(slot)<ret,
            '保存函数内部次序异常，停止调试')
    info={'start':min(slot),'copy-start':a,'backup-end':a+4,'invalidate':first,
          'primary-copy':b,'copy-end':b+4,'precommit':pub,'published':pub+4,
          'retire':ret,'retired':ret+4,'copy-byte':move,'copy-next':move+4}
    require(len(set(info.values()))==len(info),'不同阶段的断点重叠')
    all_words={**slot,**bank,**copy}
    return {k:(pc,all_words[pc][0]) for k,pc in info.items()}

def inspect_layout(root,build):
    approve(build)
    header=(root/'src/kernel/services.h').read_text()
    for name,address in [('SAVE_BASE',0x1000000),('SAVE_STRIDE',0x80000),('SAVE_ROLLBACK',0x1200000)]:
        m=re.findall(r'\b'+name+r'\s*=\s*(0x[0-9a-fA-F]+)[uU]?\b',header)
        require(len(m)==1 and int(m[0],16)==address,('存档布局不兼容',name))
    return scan(root/'build/kernel.elf')
