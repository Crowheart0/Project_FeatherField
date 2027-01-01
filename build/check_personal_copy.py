import sys,shutil,tempfile,hashlib
from pathlib import Path
sys.path.insert(0,'scripts')
from upgrade_cases import title_load, import_slot, Session, old_record, capture
with tempfile.TemporaryDirectory() as folder:
    ram=Path(folder)/'private-test.ram'
    shutil.copyfile('saves.bin',ram)
    before=old_record(ram)
    with Session('build/player-copy-review',ram) as s:
        title_load(s)
        print([s.state()['save_slots_'+str(i)] for i in range(4)], flush=True)
        capture(s,'load-v2')
        import_slot(s,0)
        st=s.state()
        print({k:st[k] for k in ['region','cleared_mask','reward_flags','unlocked','clean_count','flight_count','atlas_seen','region_seen_0','region_seen_1','shirt','pin']},flush=True)
        assert st['reward_flags']==3 and st['atlas_seen']==1690 and st['region']==1 and st['unlocked']==2 and not st['assist']
        assert old_record(ram)==before
        s.tap_to_phase('esc',13);s.press('down');s.press('a')
        s.until(lambda:s.state()['menu_screen']==1)
        s.press('up');s.press('a')
        s.until(lambda:s.state()['menu_screen']==0 and s.state()['save_slots_3']>>31)
    with Session('build/player-copy-review/reload',ram) as s:
        title_load(s);s.press('up');s.press('a')
        s.until(lambda:s.state()['menu_screen']==0 and s.state()['reward_flags']==3)
        s.tap_to_phase('a',7)
        assert s.state()['atlas_seen']==1690 and s.state()['region']==1 and old_record(ram)==before
        print("Verified on a private copy, saved to fourth slot and reloaded. Source slot unchanged.")
