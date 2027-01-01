	.cpu arm7tdmi
	.arch armv4t
	.fpu softvfp
	.eabi_attribute 20, 1	@ Tag_ABI_FP_denormal
	.eabi_attribute 21, 1	@ Tag_ABI_FP_exceptions
	.eabi_attribute 23, 3	@ Tag_ABI_FP_number_model
	.eabi_attribute 24, 1	@ Tag_ABI_align8_needed
	.eabi_attribute 25, 1	@ Tag_ABI_align8_preserved
	.eabi_attribute 26, 1	@ Tag_ABI_enum_size
	.eabi_attribute 30, 2	@ Tag_ABI_optimization_goals
	.eabi_attribute 34, 0	@ Tag_CPU_unaligned_access
	.eabi_attribute 18, 4	@ Tag_ABI_PCS_wchar_t
	.file	"rules.c"
@ GNU C17 (15:14.2.rel1-1) version 14.2.1 20241119 (arm-none-eabi)
@	compiled by GNU C version 14.2.0, GMP version 6.3.0, MPFR version 4.2.1, MPC version 1.3.1, isl version isl-0.27-GMP

@ warning: MPFR header version 4.2.1 differs from library version 4.2.2.
@ GGC heuristics: --param ggc-min-expand=100 --param ggc-min-heapsize=131072
@ options passed: -mcpu=arm7tdmi -marm -mfloat-abi=soft -march=armv4t -O2 -ffreestanding
	.text
	.align	2
	.syntax unified
	.arm
	.type	sea_feather, %function
sea_feather:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	cmp	r2, #6	@ x,
@ src/game/sea_geometry.h:16: static inline char sea_feather(unsigned species,unsigned down,int x,int y) {
	str	lr, [sp, #-4]!	@,
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	rsble	lr, r2, #7	@ iftmp.101_49, x,
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	subgt	lr, r2, #7	@ iftmp.101_49, x,
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	cmp	r1, #0	@ down,
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	moveq	ip, r3	@ iftmp.102_50, y
@ src/game/sea_geometry.h:19:     switch(species) {
	sub	r1, r0, #30	@ tmp173, species,
@ src/game/sea_geometry.h:18:     char c=sea_wing_up[v][x];
	ldr	r0, .L44	@ tmp169,
@ src/game/sea_geometry.h:17:     int d=x<7?7-x:x-7, v=down?7-y:y;
	rsbne	ip, r3, #7	@ iftmp.102_50, y,
@ src/game/sea_geometry.h:18:     char c=sea_wing_up[v][x];
	add	r0, r0, ip, lsl #4	@ tmp171, tmp169, iftmp.102_50,
	ldrb	r0, [r0, r2]	@ zero_extendqisi2	@ <retval>, sea_wing_up[iftmp.102_50][x_54(D)]
@ src/game/sea_geometry.h:19:     switch(species) {
	ldr	r2, .L44+4	@ tmp174,
	cmp	r1, #8	@ tmp173,
	bhi	.L5		@
	ldrb	r1, [r2, r1]	@ tmp291, tmp174, tmp173
	add	pc, pc, r1, lsl #2	@ tmp291
.Lrtx7:
	nop	
	.section	.rodata
.L7:
	.byte	(.L15-.Lrtx7-4)/4
	.byte	(.L14-.Lrtx7-4)/4
	.byte	(.L13-.Lrtx7-4)/4
	.byte	(.L12-.Lrtx7-4)/4
	.byte	(.L11-.Lrtx7-4)/4
	.byte	(.L10-.Lrtx7-4)/4
	.byte	(.L9-.Lrtx7-4)/4
	.byte	(.L8-.Lrtx7-4)/4
	.byte	(.L6-.Lrtx7-4)/4
	.text
	.p2align 2
.L6:
@ src/game/sea_geometry.h:40:     case 38: if(v==5 && d==3)return '3';
	cmp	ip, #5	@ iftmp.102_50,
	cmpeq	lr, #3	@, iftmp.101_49,
	beq	.L36		@,
.L41:
@ src/game/sea_geometry.h:20:     case 30: if((d==7 && v<2)||(d==1 && v==6))return '1'; break;
	cmp	ip, #6	@ iftmp.102_50,
	cmpeq	lr, #1	@, iftmp.101_49,
	moveq	r0, #49	@ <retval>,
.L5:
@ src/game/sea_geometry.h:45: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L15:
@ src/game/sea_geometry.h:20:     case 30: if((d==7 && v<2)||(d==1 && v==6))return '1'; break;
	cmp	ip, #1	@ iftmp.102_50,
	cmple	lr, #7	@, iftmp.101_49,
	bne	.L41		@,
.L34:
@ src/game/sea_geometry.h:20:     case 30: if((d==7 && v<2)||(d==1 && v==6))return '1'; break;
	mov	r0, #49	@ <retval>,
	b	.L5		@
.L14:
@ src/game/sea_geometry.h:21:     case 31: if((v==3 && d>=2 && d<=6)||(v==4 && d==5))return '2'; break;
	sub	r1, ip, #3	@, iftmp.102_50,
	rsbs	r3, r1, #0	@ tmp195,,
	adc	r3, r3, r1	@ tmp195, tmp195,
	cmp	lr, #1	@ iftmp.101_49,
	movle	r3, #0	@ tmp195,
	cmp	r3, #0	@ tmp195,
	beq	.L16		@,
@ src/game/sea_geometry.h:21:     case 31: if((v==3 && d>=2 && d<=6)||(v==4 && d==5))return '2'; break;
	cmp	lr, #7	@ iftmp.101_49,
	movne	r0, #50	@ <retval>,
	b	.L5		@
.L13:
@ src/game/sea_geometry.h:22:     case 32: if(d>=6 && v==0)return ' ';
	cmp	lr, #5	@ iftmp.101_49,
	movle	r3, #0	@ tmp209,
	movgt	r3, #1	@ tmp209,
	cmp	ip, #0	@ iftmp.102_50,
	movne	r3, #0	@ tmp209,
	cmp	r3, #0	@ tmp209,
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	movne	r0, #32	@ <retval>,
@ src/game/sea_geometry.h:22:     case 32: if(d>=6 && v==0)return ' ';
	bne	.L5		@,
@ src/game/sea_geometry.h:23:              if(d==1 && v==7)return '3';
	cmp	lr, #1	@ iftmp.101_49,
	cmpeq	ip, #7	@, iftmp.102_50,
	moveq	r0, #51	@ <retval>,
	b	.L5		@
.L12:
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	ip, #7	@ iftmp.102_50,
	beq	.L43		@,
@ src/game/sea_geometry.h:26:              if(d>5 && v<2)return ' ';
	cmp	lr, #5	@ tmp223,
	movgt	lr, #1	@ tmp223,
	movle	lr, #0	@ tmp223,
	cmp	ip, #1	@ iftmp.102_50,
	movgt	lr, #0	@ tmp223,
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	lr, #0	@ tmp223,
	movne	r0, #32	@ <retval>,
	b	.L5		@
.L11:
@ src/game/sea_geometry.h:28:     case 34: if(y>4 && d==y-4)return '3';
	cmp	r3, #4	@ y,
	ble	.L5		@,
@ src/game/sea_geometry.h:28:     case 34: if(y>4 && d==y-4)return '3';
	sub	r2, r3, #4	@ _22, y,
@ src/game/sea_geometry.h:28:     case 34: if(y>4 && d==y-4)return '3';
	cmp	r2, lr	@ _22, iftmp.101_49
	beq	.L36		@,
@ src/game/sea_geometry.h:29:              if(y>5 && d==0)return ' ';
	subs	r3, r3, #5	@ tmp231, tmp231,
	movne	r3, #1	@ tmp231,
	b	.L40		@
.L10:
@ src/game/sea_geometry.h:31:     case 35: if(y>4 && d==1)return '2';
	cmp	r3, #4	@ y,
	movle	r2, #0	@ tmp238,
	movgt	r2, #1	@ tmp238,
	cmp	lr, #1	@ iftmp.101_49,
	movne	r2, #0	@ tmp238,
	cmp	r2, #0	@ tmp238,
@ src/game/sea_geometry.h:21:     case 31: if((v==3 && d>=2 && d<=6)||(v==4 && d==5))return '2'; break;
	movne	r0, #50	@ <retval>,
@ src/game/sea_geometry.h:31:     case 35: if(y>4 && d==1)return '2';
	bne	.L5		@,
@ src/game/sea_geometry.h:32:              if(y>5 && d==0)return ' ';
	cmp	r3, #5	@ tmp245,
	movle	r3, #0	@ tmp245,
	movgt	r3, #1	@ tmp245,
.L40:
	cmp	lr, #0	@ iftmp.101_49,
	movne	r3, #0	@ tmp245,
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	r3, #0	@ tmp245,
	movne	r0, #32	@ <retval>,
@ src/game/sea_geometry.h:45: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L9:
@ src/game/sea_geometry.h:34:     case 36: if(d==3 && v==2)return '1';
	sub	r2, ip, #2	@, iftmp.102_50,
	rsbs	r3, r2, #0	@ _33,,
	adc	r3, r3, r2	@ _33, _33,
@ src/game/sea_geometry.h:34:     case 36: if(d==3 && v==2)return '1';
	cmp	lr, #3	@ iftmp.101_49,
	movne	r2, #0	@, tmp252
	andeq	r2, r3, #1	@,, tmp252, _33
	cmp	r2, #0	@ tmp252,
	bne	.L34		@,
@ src/game/sea_geometry.h:35:              if(d==4 && v==2)return '3';
	cmp	lr, #4	@ iftmp.101_49,
	movne	r3, #0	@, tmp257
	andeq	r3, r3, #1	@,, tmp257, _33
	cmp	r3, #0	@ tmp257,
	bne	.L36		@,
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	lr, #6	@ iftmp.101_49,
	cmpeq	ip, #0	@, iftmp.102_50,
	moveq	r0, #32	@ <retval>,
	b	.L5		@
.L8:
@ src/game/sea_geometry.h:38:     case 37: if(d>3)return v==3?'1':v==4 && d<=5?'2':' ';
	cmp	lr, #3	@ iftmp.101_49,
	ble	.L5		@,
@ src/game/sea_geometry.h:38:     case 37: if(d>3)return v==3?'1':v==4 && d<=5?'2':' ';
	cmp	ip, #3	@ iftmp.102_50,
	beq	.L34		@,
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	lr, #5	@ iftmp.101_49,
	cmple	ip, #4	@, iftmp.102_50,
	moveq	r0, #50	@ <retval>,
	movne	r0, #32	@ <retval>,
	b	.L5		@
.L16:
@ src/game/sea_geometry.h:21:     case 31: if((v==3 && d>=2 && d<=6)||(v==4 && d==5))return '2'; break;
	cmp	ip, #4	@ iftmp.102_50,
	cmpeq	lr, #5	@, iftmp.101_49,
	moveq	r0, #50	@ <retval>,
	b	.L5		@
.L36:
@ src/game/sea_geometry.h:23:              if(d==1 && v==7)return '3';
	mov	r0, #51	@ <retval>,
	b	.L5		@
.L43:
@ src/game/sea_geometry.h:25:     case 33: if(v==7)return d==1?'1':' ';
	cmp	lr, #1	@ iftmp.101_49,
	moveq	r0, #49	@ <retval>,
	movne	r0, #32	@ <retval>,
	b	.L5		@
.L45:
	.align	2
.L44:
	.word	.LANCHOR0
	.word	.L7
	.size	sea_feather, .-sea_feather
	.align	2
	.syntax unified
	.arm
	.type	move_camera, %function
move_camera:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:77:     int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	lsr	r3, r1, #5	@ tmp142, keys,
@ src/game/rules.c:77:     int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	lsl	ip, r1, #27	@ _2, keys,
@ src/game/rules.c:77:     int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	and	r3, r3, #1	@ _5, tmp142,
@ src/game/rules.c:79:     g->camera_x=bounded(g->camera_x+6*dx,20,220);
	ldr	r2, [r0, #108]	@ _13, g_23(D)->camera_x
@ src/game/rules.c:77:     int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	rsb	r3, r3, ip, lsr #31	@ dx_20, _5, _2,
@ src/game/rules.c:79:     g->camera_x=bounded(g->camera_x+6*dx,20,220);
	add	r3, r3, r3, lsl #1	@ _14, dx_20, dx_20,
@ src/game/rules.c:79:     g->camera_x=bounded(g->camera_x+6*dx,20,220);
	add	r2, r2, r3, lsl #1	@ _28, _13, _14,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r2, #220	@ _28,
	movge	r2, #220	@ _28,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r2, #20	@ _28,
	movlt	r2, #20	@ _28,
@ src/game/rules.c:78:     int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
	lsr	r3, r1, #6	@ tmp151, keys,
@ src/game/rules.c:79:     g->camera_x=bounded(g->camera_x+6*dx,20,220);
	str	r2, [r0, #108]	@ _28, g_23(D)->camera_x
@ src/game/rules.c:78:     int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
	lsl	r1, r1, #24	@ _8, keys,
@ src/game/rules.c:78:     int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
	and	r3, r3, #1	@ _11, tmp151,
@ src/game/rules.c:80:     g->camera_y=bounded(g->camera_y+5*dy,20,86);
	ldr	r2, [r0, #112]	@ _16, g_23(D)->camera_y
@ src/game/rules.c:78:     int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
	rsb	r3, r3, r1, lsr #31	@ dy_21, _11, _8,
@ src/game/rules.c:80:     g->camera_y=bounded(g->camera_y+5*dy,20,86);
	add	r3, r3, r3, lsl #2	@ _17, dy_21, dy_21,
@ src/game/rules.c:80:     g->camera_y=bounded(g->camera_y+5*dy,20,86);
	add	r3, r3, r2	@ _29, _17, _16
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r3, #86	@ _29,
	movge	r3, #86	@ _29,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r3, #20	@ _29,
	movlt	r3, #20	@ _29,
@ src/game/rules.c:80:     g->camera_y=bounded(g->camera_y+5*dy,20,86);
	str	r3, [r0, #112]	@ _29, g_23(D)->camera_y
@ src/game/rules.c:81: }
	bx	lr	@
	.size	move_camera, .-move_camera
	.align	2
	.syntax unified
	.arm
	.type	sound, %function
sound:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r3, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _1, g_10(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _2, _1,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _3, _2,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, r1	@ _4, _3, tmp130
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _4, g_10(D)->sound_event
.L50:
	add	r2, r0, r3, lsl #2	@ _15, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _5, MEM <volatile uint32_t> [(volatile struct GameState *)_15 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _5,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L52		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L50		@,
	bx	lr	@
.L52:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _6, g_10(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _6, MEM <volatile uint32_t> [(volatile struct GameState *)_15 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	bx	lr	@
	.size	sound, .-sound
	.align	2
	.syntax unified
	.arm
	.type	remember_photo, %function
remember_photo:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	push	{r4, r5, lr}	@
@ src/game/expedition.h:7:     g->behavior[id]|=1u<<pose;
	mov	r5, #1	@ tmp152,
@ src/game/expedition.h:4:     unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
	ldr	ip, [r0, #124]	@ _1, g_36(D)->region
@ src/game/expedition.h:4:     unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
	cmp	ip, #12	@ _1,
@ src/game/expedition.h:4:     unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
	ldreq	r4, [r0, #436]	@ _2, g_36(D)->sea_day
@ src/game/expedition.h:4:     unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
	ldrne	r4, [r0, #24]	@ iftmp.118_30, g_36(D)->time
@ src/game/expedition.h:5:     if(!g->first_photo) g->first_photo=id+1;
	ldr	ip, [r0, #744]	@ _3, g_36(D)->first_photo
@ src/game/expedition.h:4:     unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
	subeq	r4, r4, #1	@ iftmp.118_30, _2,
@ src/game/expedition.h:5:     if(!g->first_photo) g->first_photo=id+1;
	cmp	ip, #0	@ _3,
@ src/game/expedition.h:5:     if(!g->first_photo) g->first_photo=id+1;
	addeq	ip, r1, #1	@ _4, id,
@ src/game/expedition.h:5:     if(!g->first_photo) g->first_photo=id+1;
	streq	ip, [r0, #744]	@ _4, g_36(D)->first_photo
	add	ip, r0, r1, lsl #2	@ _49, g, id,
@ src/game/expedition.h:6:     if(!g->origin[id])g->origin[id]=g->region+1;
	ldr	lr, [ip, #1164]	@ _5, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 1164B]
@ src/game/expedition.h:6:     if(!g->origin[id])g->origin[id]=g->region+1;
	cmp	lr, #0	@ _5,
@ src/game/expedition.h:6:     if(!g->origin[id])g->origin[id]=g->region+1;
	ldreq	lr, [r0, #124]	@ _6, g_36(D)->region
@ src/game/expedition.h:6:     if(!g->origin[id])g->origin[id]=g->region+1;
	addeq	lr, lr, #1	@ _7, _6,
@ src/game/expedition.h:6:     if(!g->origin[id])g->origin[id]=g->region+1;
	streq	lr, [ip, #1164]	@ _7, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 1164B]
@ src/game/expedition.h:7:     g->behavior[id]|=1u<<pose;
	ldr	lr, [ip, #852]	@ _8, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 852B]
@ src/game/expedition.h:7:     g->behavior[id]|=1u<<pose;
	orr	lr, lr, r5, lsl r2	@ _10, _8, tmp152,
	str	lr, [ip, #852]	@ _10, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 852B]
@ src/game/expedition.h:8:     g->record_count++;
	ldr	lr, [r0, #848]	@ _11, g_36(D)->record_count
@ src/game/expedition.h:8:     g->record_count++;
	add	lr, lr, r5	@ _12, _11,
	str	lr, [r0, #848]	@ _12, g_36(D)->record_count
@ src/game/expedition.h:9:     if(rating>(g->photo[id]&3u)) {
	ldr	lr, [ip, #1008]	@ _13, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 1008B]
@ src/game/expedition.h:9:     if(rating>(g->photo[id]&3u)) {
	and	lr, lr, #3	@ _14, _13,
@ src/game/expedition.h:9:     if(rating>(g->photo[id]&3u)) {
	cmp	lr, r3	@ _14, rating
	bcs	.L58		@,
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	ldr	lr, [r0, #124]	@ _19, g_36(D)->region
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	orr	r2, r3, r2, lsl #2	@ _16, rating, pose,
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	orr	r2, r2, lr, lsl #6	@ _53, _16, _19,
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	ldr	lr, [r0, #756]	@ _22, g_36(D)->season
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	orr	r2, r2, lr, lsl #10	@ _52, _53, _22,
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	ldr	lr, [r0, #760]	@ _25, g_36(D)->weather
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	orr	r2, r2, lr, lsl #12	@ _51, _52, _25,
	orr	r2, r2, r4, lsl #4	@ _27, _51, iftmp.118_30,
@ src/game/expedition.h:10:         g->photo[id]=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
	str	r2, [ip, #1008]	@ _27, MEM <volatile uint32_t> [(volatile struct GameState *)_49 + 1008B]
.L58:
@ src/game/expedition.h:12:     if(rating>g->best_rating) {g->best_rating=rating;g->best_photo=id+1;}
	ldr	r2, [r0, #812]	@ _28, g_36(D)->best_rating
@ src/game/expedition.h:12:     if(rating>g->best_rating) {g->best_rating=rating;g->best_photo=id+1;}
	cmp	r2, r3	@ _28, rating
@ src/game/expedition.h:12:     if(rating>g->best_rating) {g->best_rating=rating;g->best_photo=id+1;}
	addcc	r1, r1, #1	@ _29, id,
@ src/game/expedition.h:12:     if(rating>g->best_rating) {g->best_rating=rating;g->best_photo=id+1;}
	strcc	r3, [r0, #812]	@ rating, g_36(D)->best_rating
@ src/game/expedition.h:13: }
	pop	{r4, r5, lr}	@
@ src/game/expedition.h:12:     if(rating>g->best_rating) {g->best_rating=rating;g->best_photo=id+1;}
	strcc	r1, [r0, #748]	@ _29, g_36(D)->best_photo
@ src/game/expedition.h:13: }
	bx	lr	@
	.size	remember_photo, .-remember_photo
	.align	2
	.syntax unified
	.arm
	.type	local_scene, %function
local_scene:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/expedition.h:123:     int wait=g->encounter_ticks>=48,fly=pose==FIELD_FLUTTER;
	ldr	r3, [r0, #836]	@ _1, g_30(D)->encounter_ticks
@ src/game/expedition.h:122: static int local_scene(const volatile GameState *g,unsigned pose,int gold) {
	str	lr, [sp, #-4]!	@,
@ src/game/expedition.h:123:     int wait=g->encounter_ticks>=48,fly=pose==FIELD_FLUTTER;
	cmp	r3, #47	@ _1,
@ src/game/expedition.h:124:     switch(g->region) {
	ldr	lr, .L88	@ tmp164,
@ src/game/expedition.h:124:     switch(g->region) {
	ldr	r3, [r0, #124]	@ _3, g_30(D)->region
@ src/game/expedition.h:123:     int wait=g->encounter_ticks>=48,fly=pose==FIELD_FLUTTER;
	movls	ip, #0	@ _2,
	movhi	ip, #1	@ _2,
@ src/game/expedition.h:124:     switch(g->region) {
	cmp	r3, #10	@ _3,
	bhi	.L62		@
	ldrb	r3, [lr, r3]	@ tmp210, tmp164, _3
	add	pc, pc, r3, lsl #2	@ tmp210
.Lrtx64:
	nop	
	.section	.rodata
.L64:
	.byte	(.L74-.Lrtx64-4)/4
	.byte	(.L73-.Lrtx64-4)/4
	.byte	(.L86-.Lrtx64-4)/4
	.byte	(.L71-.Lrtx64-4)/4
	.byte	(.L70-.Lrtx64-4)/4
	.byte	(.L69-.Lrtx64-4)/4
	.byte	(.L68-.Lrtx64-4)/4
	.byte	(.L67-.Lrtx64-4)/4
	.byte	(.L66-.Lrtx64-4)/4
	.byte	(.L65-.Lrtx64-4)/4
	.byte	(.L63-.Lrtx64-4)/4
	.text
	.p2align 2
.L63:
@ src/game/expedition.h:135:     case 10:return g->habitat==1 && gold;
	ldr	r3, [r0, #8]	@ _24, g_30(D)->habitat
@ src/game/expedition.h:135:     case 10:return g->habitat==1 && gold;
	cmp	r3, #1	@ _24,
	movne	r0, #0	@, <retval>
	andeq	r0, r2, #1	@,, <retval>, gold
.L61:
@ src/game/expedition.h:138: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L74:
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	ldr	r3, [r0, #8]	@ _4, g_30(D)->habitat
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	cmp	r3, #1	@ _4,
	beq	.L87		@,
.L82:
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	mov	r0, #0	@ <retval>,
@ src/game/expedition.h:138: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L73:
@ src/game/expedition.h:126:     case 1:return g->habitat==0 && !g->focus_misses;
	ldr	r3, [r0, #8]	@ _6, g_30(D)->habitat
@ src/game/expedition.h:126:     case 1:return g->habitat==0 && !g->focus_misses;
	cmp	r3, #0	@ _6,
	bne	.L82		@,
.L85:
@ src/game/expedition.h:130:     case 5:return g->airborne && !g->focus_misses;
	ldr	r0, [r0, #72]	@ _16,
@ src/game/expedition.h:130:     case 5:return g->airborne && !g->focus_misses;
	rsbs	r0, r0, #1	@ <retval>, _16,
	movcc	r0, #0	@ <retval>,
	b	.L61		@
.L62:
@ src/game/expedition.h:136:     default:return g->airborne && wait && gold;
	ldr	r3, [r0, #92]	@ _25, g_30(D)->airborne
@ src/game/expedition.h:136:     default:return g->airborne && wait && gold;
	cmp	r3, #0	@ _25,
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	moveq	r0, r3	@ <retval>, _25
@ src/game/expedition.h:136:     default:return g->airborne && wait && gold;
	beq	.L61		@,
.L86:
@ src/game/expedition.h:136:     default:return g->airborne && wait && gold;
	and	r0, r2, ip	@ <retval>, gold, _2
	b	.L61		@
.L68:
@ src/game/expedition.h:131:     case 6:return !g->habitat && !g->location && wait;
	ldr	r3, [r0, #8]	@ _17, g_30(D)->habitat
@ src/game/expedition.h:131:     case 6:return !g->habitat && !g->location && wait;
	cmp	r3, #0	@ _17,
	bne	.L82		@,
@ src/game/expedition.h:131:     case 6:return !g->habitat && !g->location && wait;
	ldr	r3, [r0, #52]	@ _18, g_30(D)->location
@ src/game/expedition.h:131:     case 6:return !g->habitat && !g->location && wait;
	cmp	r3, #0	@ _18,
	movne	r0, #0	@, <retval>
	andeq	r0, ip, #1	@,, <retval>, _2
	b	.L61		@
.L67:
@ src/game/expedition.h:132:     case 7:return g->habitat!=g->location && fly;
	ldr	r2, [r0, #8]	@ _19, g_30(D)->habitat
@ src/game/expedition.h:132:     case 7:return g->habitat!=g->location && fly;
	sub	r1, r1, #3	@, pose,
@ src/game/expedition.h:132:     case 7:return g->habitat!=g->location && fly;
	ldr	r3, [r0, #52]	@ _20, g_30(D)->location
@ src/game/expedition.h:132:     case 7:return g->habitat!=g->location && fly;
	rsbs	r0, r1, #0	@ <retval>,,
	adc	r0, r0, r1	@ <retval>, <retval>,
	cmp	r2, r3	@ _19, _20
	moveq	r0, #0	@ <retval>,
	b	.L61		@
.L66:
@ src/game/expedition.h:133:     case 8:return g->time==0 && gold;
	ldr	r3, [r0, #24]	@ _21, g_30(D)->time
@ src/game/expedition.h:133:     case 8:return g->time==0 && gold;
	cmp	r3, #0	@ _21,
	movne	r0, #0	@, <retval>
	andeq	r0, r2, #1	@,, <retval>, gold
	b	.L61		@
.L65:
@ src/game/expedition.h:134:     case 9:return !g->airborne && g->habitat==0;
	ldr	r3, [r0, #92]	@ _22, g_30(D)->airborne
@ src/game/expedition.h:134:     case 9:return !g->airborne && g->habitat==0;
	cmp	r3, #0	@ _22,
	bne	.L82		@,
@ src/game/expedition.h:134:     case 9:return !g->airborne && g->habitat==0;
	ldr	r0, [r0, #8]	@ _23, g_30(D)->habitat
@ src/game/expedition.h:134:     case 9:return !g->airborne && g->habitat==0;
	rsbs	r0, r0, #1	@ <retval>, _23,
	movcc	r0, #0	@ <retval>,
	b	.L61		@
.L70:
@ src/game/expedition.h:129:     case 4:return g->habitat==1 && (g->seen&56u);
	ldr	r3, [r0, #8]	@ _12, g_30(D)->habitat
@ src/game/expedition.h:129:     case 4:return g->habitat==1 && (g->seen&56u);
	cmp	r3, #1	@ _12,
	bne	.L82		@,
@ src/game/expedition.h:129:     case 4:return g->habitat==1 && (g->seen&56u);
	ldr	r3, [r0, #32]	@ _13, g_30(D)->seen
@ src/game/expedition.h:129:     case 4:return g->habitat==1 && (g->seen&56u);
	tst	r3, #56	@ _13,
	movne	r0, #1	@ <retval>,
	moveq	r0, #0	@ <retval>,
	b	.L61		@
.L69:
@ src/game/expedition.h:130:     case 5:return g->airborne && !g->focus_misses;
	ldr	r2, [r0, #92]	@ _15, g_30(D)->airborne
@ src/game/expedition.h:130:     case 5:return g->airborne && !g->focus_misses;
	cmp	r2, #0	@ _15,
	beq	.L82		@,
	b	.L85		@
.L71:
@ src/game/expedition.h:128:     case 3:return g->time==0 && g->habitat==1;
	ldr	r3, [r0, #24]	@ _10, g_30(D)->time
@ src/game/expedition.h:128:     case 3:return g->time==0 && g->habitat==1;
	cmp	r3, #0	@ _10,
	bne	.L82		@,
@ src/game/expedition.h:128:     case 3:return g->time==0 && g->habitat==1;
	ldr	r0, [r0, #8]	@ _11, g_30(D)->habitat
@ src/game/expedition.h:128:     case 3:return g->time==0 && g->habitat==1;
	sub	ip, r0, #1	@, _11,
	rsbs	r0, ip, #0	@ <retval>,,
	adc	r0, r0, ip	@ <retval>, <retval>,
	b	.L61		@
.L87:
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	ldr	r0, [r0, #24]	@ _5, g_30(D)->time
@ src/game/expedition.h:125:     case 0:return g->habitat==1 && g->time==1;
	sub	lr, r0, #1	@, _5,
	rsbs	r0, lr, #0	@ <retval>,,
	adc	r0, r0, lr	@ <retval>, <retval>,
	b	.L61		@
.L89:
	.align	2
.L88:
	.word	.L64
	.size	local_scene, .-local_scene
	.align	2
	.syntax unified
	.arm
	.type	crew_offer_due, %function
crew_offer_due:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ldr	r3, [r0, #124]	@ _1, g_12(D)->region
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	cmp	r3, #11	@ _1,
	bhi	.L92		@,
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	mov	r2, #1	@ tmp127,
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ldr	r3, [r0, #368]	@ _2, g_12(D)->reward_flags
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ldr	r1, [r0, #124]	@ _3, g_12(D)->region
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ands	r3, r3, r2, lsl r1	@, _5, _2, tmp127,
	beq	.L92		@,
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ldr	r3, [r0, #420]	@ _6, g_12(D)->crew
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ldr	r1, [r0, #124]	@ _7, g_12(D)->region
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	ands	r3, r3, r2, lsl r1	@, tmp136, _6, tmp127,
	moveq	r0, r2	@ <retval>,
	movne	r0, #0	@ <retval>,
	bx	lr	@
.L92:
@ src/game/reward.h:130:     return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
	mov	r0, #0	@ <retval>,
	bx	lr	@
	.size	crew_offer_due, .-crew_offer_due
	.align	2
	.syntax unified
	.arm
	.type	gift_next, %function
gift_next:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/reward.h:165:     if (cursor>=REGION_COUNT+2) cursor=REGION_COUNT;
	cmp	r1, #13	@ cursor,
@ src/game/reward.h:164:                                                  unsigned cursor, int backwards) {
	mov	ip, r0	@ g, tmp129
@ src/game/reward.h:165:     if (cursor>=REGION_COUNT+2) cursor=REGION_COUNT;
	mov	r3, #14	@ ivtmp_26,
	movls	r0, r1	@ <retval>, cursor
	movhi	r0, #12	@ <retval>,
	b	.L103		@
.L124:
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	cmp	r0, #0	@ <retval>,
	bne	.L97		@,
@ src/game/reward.h:154:     if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
	ldr	r1, [ip, #464]	@ _40, g_14(D)->sea_gift
@ src/game/reward.h:154:     if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
	cmp	r1, #0	@ _40,
	bne	.L107		@,
@ src/game/reward.h:166:     for (unsigned i=0;i<REGION_COUNT+2;i++) {
	subs	r3, r3, #1	@ ivtmp_26, ivtmp_26,
	bxeq	lr	@
.L121:
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	mov	r0, #13	@ <retval>,
.L97:
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	sub	r0, r0, #1	@ <retval>, <retval>,
.L101:
@ src/game/reward.h:154:     if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
	cmp	r0, #13	@ <retval>,
	beq	.L99		@,
@ src/game/reward.h:155:     if (slot==REGION_COUNT) return g->about_gift?1u:0u;
	cmp	r0, #12	@ <retval>,
	beq	.L123		@,
.L102:
@ src/game/reward.h:156:     return (g->reward_flags>>slot)&1u;
	ldr	r1, [ip, #368]	@ _19, g_14(D)->reward_flags
@ src/game/reward.h:156:     return (g->reward_flags>>slot)&1u;
	lsr	r1, r1, r0	@ _20, _19, <retval>
@ src/game/reward.h:169:         if (gift_owned(g,cursor)) return cursor;
	tst	r1, #1	@ _20,
	bxne	lr	@
@ src/game/reward.h:166:     for (unsigned i=0;i<REGION_COUNT+2;i++) {
	subs	r3, r3, #1	@ ivtmp_26, ivtmp_26,
	beq	.L109		@,
.L103:
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	cmp	r2, #0	@ backwards,
	bne	.L124		@,
@ src/game/reward.h:168:         else cursor=cursor+1<REGION_COUNT+2 ? cursor+1 : 0;
	add	r0, r0, #1	@ <retval>, <retval>,
@ src/game/reward.h:168:         else cursor=cursor+1<REGION_COUNT+2 ? cursor+1 : 0;
	cmp	r0, #13	@ <retval>,
	bls	.L101		@,
.L122:
@ src/game/reward.h:168:         else cursor=cursor+1<REGION_COUNT+2 ? cursor+1 : 0;
	mov	r0, r2	@ <retval>, backwards
	b	.L102		@
.L123:
@ src/game/reward.h:155:     if (slot==REGION_COUNT) return g->about_gift?1u:0u;
	ldr	r1, [ip, #628]	@ _18, g_14(D)->about_gift
@ src/game/reward.h:155:     if (slot==REGION_COUNT) return g->about_gift?1u:0u;
	cmp	r1, #0	@ _18,
	bxne	lr	@
@ src/game/reward.h:166:     for (unsigned i=0;i<REGION_COUNT+2;i++) {
	subs	r3, r3, #1	@ ivtmp_26, ivtmp_26,
	beq	.L109		@,
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	cmp	r2, #0	@ backwards,
	bne	.L97		@,
.L99:
@ src/game/reward.h:154:     if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
	ldr	r1, [ip, #464]	@ _17, g_14(D)->sea_gift
@ src/game/reward.h:154:     if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
	cmp	r1, #0	@ _17,
	bne	.L107		@,
@ src/game/reward.h:166:     for (unsigned i=0;i<REGION_COUNT+2;i++) {
	subs	r0, r3, #1	@ <retval>, ivtmp_26,
	bxeq	lr	@
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	cmp	r2, #0	@ backwards,
@ src/game/reward.h:166:     for (unsigned i=0;i<REGION_COUNT+2;i++) {
	mov	r3, r0	@ ivtmp_26, <retval>
@ src/game/reward.h:167:         if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
	bne	.L121		@,
	b	.L122		@
.L107:
@ src/game/reward.h:169:         if (gift_owned(g,cursor)) return cursor;
	mov	r0, #13	@ <retval>,
	bx	lr	@
.L109:
@ src/game/reward.h:171:     return 0;
	mov	r0, r3	@ <retval>, ivtmp_26
@ src/game/reward.h:172: }
	bx	lr	@
	.size	gift_next, .-gift_next
	.align	2
	.syntax unified
	.arm
	.type	reward_cycle_value, %function
reward_cycle_value:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 24
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/reward.h:205:     out[n++]=0;
	mov	ip, #1	@ n,
@ src/game/reward.h:211: static __attribute__((unused)) unsigned reward_cycle_value(const volatile GameState *g, unsigned value, unsigned kind, int backwards) {
	push	{r4, r5, r6, lr}	@
@ src/game/reward.h:203:     const uint8_t *maps=kind==1?pin_maps:filter_maps;
	ldr	r4, .L155	@ tmp150,
	cmp	r2, ip	@ tmp156,
	sub	r5, r4, #4	@ tmp151, tmp150,
@ src/game/reward.h:205:     out[n++]=0;
	mov	lr, #0	@ tmp140,
@ src/game/reward.h:203:     const uint8_t *maps=kind==1?pin_maps:filter_maps;
	moveq	r4, r5	@ iftmp.144_19, tmp151
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	mov	r6, ip	@ tmp143, n
@ src/game/reward.h:211: static __attribute__((unused)) unsigned reward_cycle_value(const volatile GameState *g, unsigned value, unsigned kind, int backwards) {
	sub	sp, sp, #24	@,,
@ src/game/reward.h:206:     for (unsigned i=0;i<4;i++)
	mov	r2, lr	@ i, tmp140
@ src/game/reward.h:205:     out[n++]=0;
	str	lr, [sp]	@ tmp140, MEM[(unsigned int *)&allowed]
	sub	lr, r4, #1	@ ivtmp.348, iftmp.144_19,
.L128:
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	ldr	r4, [r0, #368]	@ _18, g_7(D)->reward_flags
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	ldrb	r5, [lr, #1]!	@ zero_extendqisi2	@ _23, MEM[(const uint8_t *)_48]
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	ands	r4, r4, r6, lsl r5	@, tmp158, _18, tmp143,
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	addne	r4, sp, #24	@ tmp160,,
	addne	r4, r4, ip, lsl #2	@ tmp145, tmp160, n,
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	add	r2, r2, #1	@ i, i,
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	strne	r2, [r4, #-24]	@ i, *_29
@ src/game/reward.h:207:         if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
	addne	ip, ip, #1	@ n, n,
@ src/game/reward.h:206:     for (unsigned i=0;i<4;i++)
	cmp	r2, #4	@ i,
	bne	.L128		@,
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	cmp	ip, #0	@ n,
	beq	.L129		@,
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	mov	r2, #0	@ i,
	mov	r0, sp	@ ivtmp.341,
	b	.L131		@
.L154:
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	add	r2, r2, #1	@ i, i,
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	cmp	r2, ip	@ i, n
	beq	.L153		@,
.L131:
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	ldr	lr, [r0], #4	@ _1, MEM[(unsigned int *)_38]
@ src/game/reward.h:213:     for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
	cmp	lr, r1	@ _1, value
	bne	.L154		@,
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	cmp	r3, #0	@ backwards,
	beq	.L135		@,
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	cmp	r2, #0	@ i,
	beq	.L133		@,
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	sub	r2, r2, #1	@ index, i,
.L136:
@ src/game/reward.h:216:     return allowed[index];
	add	r2, sp, r2, lsl #2	@ tmp147,, index,
	ldr	r0, [r2]	@ <retval>, allowed[index_4]
@ src/game/reward.h:217: }
	add	sp, sp, #24	@,,
	@ sp needed	@
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L135:
@ src/game/reward.h:215:     else index=index+1==n?0:index+1;
	add	r2, r2, #1	@ index, i,
@ src/game/reward.h:215:     else index=index+1==n?0:index+1;
	cmp	r2, ip	@ index, n
	moveq	r2, #0	@ index,
	b	.L136		@
.L153:
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	cmp	r3, #0	@ backwards,
@ src/game/reward.h:212:     unsigned allowed[5],n=reward_list(allowed,g,kind),index=0;
	moveq	r2, r3	@ i, backwards
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	beq	.L135		@,
.L133:
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	sub	r2, ip, #1	@ index, n,
	b	.L136		@
.L129:
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	cmp	r3, #0	@ backwards,
@ src/game/reward.h:215:     else index=index+1==n?0:index+1;
	moveq	r2, #1	@ index,
@ src/game/reward.h:214:     if (backwards) index=index?index-1:n-1;
	beq	.L136		@,
	b	.L133		@
.L156:
	.align	2
.L155:
	.word	.LANCHOR0+132
	.size	reward_cycle_value, .-reward_cycle_value
	.align	2
	.syntax unified
	.arm
	.type	aimed_at_perch, %function
aimed_at_perch:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:248:     unsigned m=g->map_book;
	ldr	r3, [r0, #216]	@ m, g_24(D)->map_book
@ src/game/campaign.h:249:     if(!((m==0 && beside(g,world_dock_x(m),world_dock_y(m))) ||
	cmp	r3, #0	@ m,
@ src/game/campaign.h:247: static int aimed_at_perch(const volatile GameState *g,unsigned h) {
	push	{r4, lr}	@
@ src/game/campaign.h:249:     if(!((m==0 && beside(g,world_dock_x(m),world_dock_y(m))) ||
	bne	.L158		@,
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r0, #132]	@ _33, g_24(D)->map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	ip, [r0, #136]	@ _27, g_24(D)->map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	ip, ip, #1	@ dy, _27,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	lr, ip	@ _36, dy
	mul	lr, ip, lr	@ _36, dy, _36
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, #9	@ dx, _33,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	ip, lr	@ _36, _36
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	lr, r2	@ _37, dx
	mla	lr, r2, lr, ip	@ _37, dx, _37, _36
@ src/game/campaign.h:249:     if(!((m==0 && beside(g,world_dock_x(m),world_dock_y(m))) ||
	cmp	lr, #1	@ _37,
	ble	.L166		@,
.L159:
@ src/game/campaign_rules_data.h:53: unsigned world_post_x(unsigned map) { return province_map[map].post_x; }
	ldr	lr, .L168	@ tmp218,
	rsb	ip, r3, r3, lsl #3	@ tmp171, m, m,
	add	ip, lr, ip, lsl #1	@ tmp173, tmp218, tmp171,
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	r4, [ip, #149]	@ zero_extendqisi2	@ y.64_44, province_map[m_25].post_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r0, #132]	@ _38, g_24(D)->map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	ip, [ip, #148]	@ zero_extendqisi2	@ x.63_40, province_map[m_25].post_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, ip	@ dx, _38, x.63_40
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	ip, [r0, #136]	@ _42, g_24(D)->map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	ip, ip, r4	@ dy, _42, y.64_44
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r4, ip	@ _47, dy
	mul	r4, ip, r4	@ _47, dy, _47
	mov	ip, r4	@ _47, _47
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r4, r2	@ _48, dx
	mla	r4, r2, r4, ip	@ _48, dx, _48, _47
@ src/game/campaign.h:250:          (m<3 && beside(g,world_post_x(m),world_post_y(m)))))return 1;
	cmp	r4, #1	@ _48,
	bgt	.L163		@,
.L160:
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	add	r3, r3, r3, lsl #1	@ tmp190, m, m,
@ src/game/campaign.h:251:     int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
	ldr	r2, [r0, #132]	@ _1, g_24(D)->map_x
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	add	r1, r3, r1	@ tmp191, tmp190, h
@ src/game/campaign.h:251:     int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
	ldr	r3, [r0, #140]	@ _3, g_24(D)->facing
@ src/game/campaign.h:251:     int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
	cmp	r3, #2	@ _3,
	addeq	r2, r2, #1	@,, _6, _1
@ src/game/campaign.h:251:     int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
	ldr	r3, [r0, #140]	@ _7, g_24(D)->facing
@ src/game/campaign.h:251:     int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
	cmp	r3, #1	@ _7,
	subeq	r2, r2, #1	@, x_29, _6
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	add	lr, lr, r1, lsl #1	@ tmp192, tmp218, tmp191,
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	ldrb	r1, [lr, #320]	@ zero_extendqisi2	@ _19, perches[m_25][h_31(D)][0]
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	cmp	r1, r2	@ _19, x_29
@ src/game/campaign.h:252:     int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
	ldr	r3, [r0, #136]	@ _10, g_24(D)->map_y
@ src/game/campaign.h:252:     int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
	ldr	r1, [r0, #140]	@ _12, g_24(D)->facing
@ src/game/campaign.h:252:     int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
	ldr	r2, [r0, #140]	@ _16, g_24(D)->facing
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	movne	r0, #0	@ <retval>,
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	beq	.L167		@,
@ src/game/campaign.h:254: }
	pop	{r4, lr}	@
	bx	lr	@
.L158:
@ src/game/campaign.h:249:     if(!((m==0 && beside(g,world_dock_x(m),world_dock_y(m))) ||
	cmp	r3, #2	@ m,
	bls	.L159		@,
.L163:
@ src/game/campaign.h:250:          (m<3 && beside(g,world_post_x(m),world_post_y(m)))))return 1;
	mov	r0, #1	@ <retval>,
@ src/game/campaign.h:254: }
	pop	{r4, lr}	@
	bx	lr	@
.L166:
	ldr	lr, .L168	@ tmp218,
	b	.L160		@
.L167:
@ src/game/campaign.h:252:     int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
	cmp	r1, #0	@ _12,
	addeq	r3, r3, #1	@,, _15, _10
@ src/game/campaign.h:252:     int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
	cmp	r2, #3	@ _16,
	subeq	r3, r3, #1	@, y_30, _15
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	ldrb	r1, [lr, #321]	@ zero_extendqisi2	@ _20, perches[m_25][h_31(D)][1]
@ src/game/campaign.h:253:     return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
	sub	r3, r3, r1	@, y_30, _20
	rsbs	r0, r3, #0	@ <retval>,,
	adc	r0, r0, r3	@ <retval>, <retval>,
@ src/game/campaign.h:254: }
	pop	{r4, lr}	@
	bx	lr	@
.L169:
	.align	2
.L168:
	.word	.LANCHOR0
	.size	aimed_at_perch, .-aimed_at_perch
	.align	2
	.syntax unified
	.arm
	.type	expedition_day, %function
expedition_day:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/expedition.h:87:     g->challenge_slot=g->challenge_done=g->trip_hits=0;
	mov	r2, #0	@ tmp141,
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	ldr	r3, [r0, #124]	@ _1, g_12(D)->region
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	ldr	ip, [r0, #24]	@ _2, g_12(D)->time
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	ldr	r1, [r0, #756]	@ _4, g_12(D)->season
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	add	r3, r3, ip	@ _3, _1, _2
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	add	r3, r3, r1	@ _5, _3, _4
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	and	r3, r3, #3	@ _6, _5,
@ src/game/expedition.h:86:     g->weather=(g->region+g->time+g->season)&3u;
	str	r3, [r0, #760]	@ _6, g_12(D)->weather
@ src/game/expedition.h:87:     g->challenge_slot=g->challenge_done=g->trip_hits=0;
	str	r2, [r0, #844]	@ tmp141, g_12(D)->trip_hits
@ src/game/expedition.h:87:     g->challenge_slot=g->challenge_done=g->trip_hits=0;
	str	r2, [r0, #832]	@ tmp141, g_12(D)->challenge_done
@ src/game/expedition.h:87:     g->challenge_slot=g->challenge_done=g->trip_hits=0;
	str	r2, [r0, #828]	@ tmp141, g_12(D)->challenge_slot
@ src/game/expedition.h:88:     if(g->reminder && g->reminder_map==g->region) {
	ldr	r3, [r0, #780]	@ _7, g_12(D)->reminder
@ src/game/expedition.h:88:     if(g->reminder && g->reminder_map==g->region) {
	cmp	r3, r2	@ _7,
	bxeq	lr	@
@ src/game/expedition.h:88:     if(g->reminder && g->reminder_map==g->region) {
	ldr	r2, [r0, #784]	@ _8, g_12(D)->reminder_map
@ src/game/expedition.h:88:     if(g->reminder && g->reminder_map==g->region) {
	ldr	r3, [r0, #124]	@ _9, g_12(D)->region
@ src/game/expedition.h:88:     if(g->reminder && g->reminder_map==g->region) {
	cmp	r2, r3	@ _8, _9
	bxne	lr	@
@ src/game/expedition.h:89:         unsigned s=g->reminder-1;
	ldr	r2, [r0, #780]	@ _18, g_12(D)->reminder
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ldr	r3, [r0, #124]	@ _20, g_12(D)->region
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ldr	r1, .L177	@ tmp144,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp148, _20, _20,
	add	r3, r1, r3	@ tmp149, tmp144, tmp148
@ src/game/expedition.h:89:         unsigned s=g->reminder-1;
	sub	r2, r2, #1	@ s, _18,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r2	@ tmp150, tmp149, s
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _22, visits[_20][s_19]
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	add	r3, r3, r3, lsl #1	@ tmp156, _22, _22,
	add	r1, r1, r3, lsl #3	@ tmp158, tmp144, tmp156,
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ldr	ip, [r0, #24]	@ _24, g_12(D)->time
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ldr	r3, [r1, #420]	@ birds[_22].preferred, birds[_22].preferred
	cmp	r3, ip	@ birds[_22].preferred, _24
	bxne	lr	@
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	mov	r1, #1	@ tmp162,
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ldr	r3, [r0, #32]	@ _25, g_12(D)->seen
@ src/game/expedition.h:90:         if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
	ands	r3, r3, r1, lsl r2	@, tmp170, _25, tmp162,
	bxne	lr	@
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	cmp	r2, #5	@ s,
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	movhi	r3, #2	@ iftmp.171_29,
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	bhi	.L172		@,
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	cmp	r2, #2	@ s,
	movls	r3, #0	@ iftmp.171_29,
	movhi	r3, #1	@ iftmp.171_29,
.L172:
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	str	r3, [r0, #8]	@ iftmp.171_29, g_12(D)->habitat
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	ldr	r3, [r0, #8]	@ _31, g_12(D)->habitat
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	add	r3, r3, r3, lsl #1	@ _32, _31, _31,
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	sub	r2, r2, r3	@ _33, s, _32
@ src/game/expedition.h:91:             g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	str	r2, [r0, #12]	@ _33, g_12(D)->selection
@ src/game/expedition.h:94: }
	bx	lr	@
.L178:
	.align	2
.L177:
	.word	.LANCHOR0
	.size	expedition_day, .-expedition_day
	.align	2
	.syntax unified
	.arm
	.type	leave_observation.constprop.0, %function
leave_observation.constprop.0:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign.h:54:     if (g->assist) return 0;
	ldr	r2, [r0, #240]	@ _2, g_1(D)->assist
@ src/game/campaign.h:54:     if (g->assist) return 0;
	cmp	r2, #0	@ _2,
	bne	.L180		@,
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	ldr	r3, [r0, #124]	@ _3, g_1(D)->region
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	sub	r3, r3, #9	@ _4, _3,
	cmp	r3, #2	@ _4,
	bhi	.L181		@,
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	ldr	r3, [r0, #252]	@ _5, g_1(D)->flight_guard
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	cmp	r3, #0	@ _5,
@ src/game/campaign.h:56:         g->flight_guard = 0;
	strne	r2, [r0, #252]	@ _2, g_1(D)->flight_guard
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	bne	.L180		@,
.L181:
@ src/game/rules.c:62:         if(campaign_penalty(g)) { if(g->energy) g->energy--; }
	ldr	r3, [r0, #16]	@ _6, g_1(D)->energy
@ src/game/rules.c:62:         if(campaign_penalty(g)) { if(g->energy) g->energy--; }
	cmp	r3, #0	@ _6,
@ src/game/rules.c:62:         if(campaign_penalty(g)) { if(g->energy) g->energy--; }
	ldrne	r3, [r0, #16]	@ _7, g_1(D)->energy
@ src/game/rules.c:62:         if(campaign_penalty(g)) { if(g->energy) g->energy--; }
	subne	r3, r3, #1	@ _8, _7,
	strne	r3, [r0, #16]	@ _8, g_1(D)->energy
@ src/game/rules.c:65:     g->focus_stage=0;
	mov	r3, #0	@ tmp128,
@ src/game/rules.c:71:     if (message==MSG_FLED || message==MSG_ESCAPE) g->sad_ticks=90;
	cmp	r1, #12	@ message,
	cmpne	r1, #9	@, message,
@ src/game/rules.c:65:     g->focus_stage=0;
	str	r3, [r0, #76]	@ tmp128, g_1(D)->focus_stage
@ src/game/rules.c:68:     g->phase=PLAY;
	mov	r2, #1	@ tmp131,
@ src/game/rules.c:66:     g->follow_left=0;
	str	r3, [r0, #80]	@ tmp128, g_1(D)->follow_left
@ src/game/rules.c:67:     g->airborne=0;
	str	r3, [r0, #92]	@ tmp128, g_1(D)->airborne
@ src/game/rules.c:71:     if (message==MSG_FLED || message==MSG_ESCAPE) g->sad_ticks=90;
	moveq	r3, #90	@ tmp139,
@ src/game/rules.c:68:     g->phase=PLAY;
	str	r2, [r0, #4]	@ tmp131, g_1(D)->phase
@ src/game/rules.c:69:     g->message=message;
	str	r1, [r0, #40]	@ message, g_1(D)->message
@ src/game/rules.c:71:     if (message==MSG_FLED || message==MSG_ESCAPE) g->sad_ticks=90;
	streq	r3, [r0, #276]	@ tmp139, g_1(D)->sad_ticks
@ src/game/rules.c:72: }
	bx	lr	@
.L180:
@ src/game/rules.c:65:     g->focus_stage=0;
	mov	r3, #0	@ tmp140,
@ src/game/rules.c:68:     g->phase=PLAY;
	mov	r1, #1	@ tmp143,
@ src/game/rules.c:69:     g->message=message;
	mov	r2, #14	@ tmp144,
@ src/game/rules.c:65:     g->focus_stage=0;
	str	r3, [r0, #76]	@ tmp140, g_1(D)->focus_stage
@ src/game/rules.c:66:     g->follow_left=0;
	str	r3, [r0, #80]	@ tmp140, g_1(D)->follow_left
@ src/game/rules.c:67:     g->airborne=0;
	str	r3, [r0, #92]	@ tmp140, g_1(D)->airborne
@ src/game/rules.c:68:     g->phase=PLAY;
	str	r1, [r0, #4]	@ tmp143, g_1(D)->phase
@ src/game/rules.c:69:     g->message=message;
	str	r2, [r0, #40]	@ tmp144, g_1(D)->message
@ src/game/rules.c:72: }
	bx	lr	@
	.size	leave_observation.constprop.0, .-leave_observation.constprop.0
	.align	2
	.syntax unified
	.arm
	.type	atlas_badges, %function
atlas_badges:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:21:     unsigned count=0;
	mov	r1, #0	@ count,
@ src/game/rules.c:162: static void atlas_badges(volatile GameState *g) {
	str	lr, [sp, #-4]!	@,
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	mov	r3, r1	@ id, count
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	mov	lr, #1	@ tmp147,
	b	.L197		@
.L194:
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ldr	r2, [r0, #680]	@ _30, MEM[(const volatile struct GameState *)g_9(D)].atlas_high
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	add	r3, r3, #1	@ id, id,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	and	r2, r2, lr, lsl ip	@ _34, _30, tmp147,
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r2, #0	@ _34,
	addne	r1, r1, #1	@,, count, count
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r3, #39	@ id,
	beq	.L202		@,
.L197:
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	cmp	r3, #31	@ id,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	sub	ip, r3, #32	@ _31, id,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	bhi	.L194		@,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	ldr	r2, [r0, #144]	@ _39, MEM[(const volatile struct GameState *)g_9(D)].atlas_seen
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	and	r2, r2, lr, lsl r3	@ _27, _39, tmp147,
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r2, #0	@ _27,
	addne	r1, r1, #1	@,, count, count
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	add	r3, r3, #1	@ id, id,
	b	.L197		@
.L202:
@ src/game/rules.c:164:     if(total) g->badges|=1u;
	cmp	r1, #0	@ count,
	beq	.L193		@,
@ src/game/rules.c:164:     if(total) g->badges|=1u;
	ldr	r3, [r0, #228]	@ _1, g_9(D)->badges
@ src/game/rules.c:165:     if(total>=10) g->badges|=1u<<1;
	cmp	r1, #9	@ count,
@ src/game/rules.c:164:     if(total) g->badges|=1u;
	orr	r3, r3, #1	@ _2, _1,
	str	r3, [r0, #228]	@ _2, g_9(D)->badges
@ src/game/rules.c:165:     if(total>=10) g->badges|=1u<<1;
	bls	.L193		@,
@ src/game/rules.c:165:     if(total>=10) g->badges|=1u<<1;
	ldr	r3, [r0, #228]	@ _3, g_9(D)->badges
@ src/game/rules.c:166:     if(total>=20) g->badges|=1u<<2;
	cmp	r1, #19	@ count,
@ src/game/rules.c:165:     if(total>=10) g->badges|=1u<<1;
	orr	r3, r3, #2	@ _4, _3,
	str	r3, [r0, #228]	@ _4, g_9(D)->badges
@ src/game/rules.c:166:     if(total>=20) g->badges|=1u<<2;
	bls	.L193		@,
@ src/game/rules.c:166:     if(total>=20) g->badges|=1u<<2;
	ldr	r3, [r0, #228]	@ _5, g_9(D)->badges
@ src/game/rules.c:166:     if(total>=20) g->badges|=1u<<2;
	orr	r3, r3, #4	@ _6, _5,
	str	r3, [r0, #228]	@ _6, g_9(D)->badges
@ src/game/rules.c:167:     if(total==SPECIES_COUNT) g->badges|=1u<<3;
	cmp	r1, #39	@ count,
@ src/game/rules.c:167:     if(total==SPECIES_COUNT) g->badges|=1u<<3;
	ldreq	r3, [r0, #228]	@ _37, g_9(D)->badges
@ src/game/rules.c:167:     if(total==SPECIES_COUNT) g->badges|=1u<<3;
	orreq	r3, r3, #8	@ _38, _37,
	streq	r3, [r0, #228]	@ _38, g_9(D)->badges
.L193:
@ src/game/rules.c:168: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
	.size	atlas_badges, .-atlas_badges
	.align	2
	.syntax unified
	.arm
	.type	start_trip, %function
start_trip:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	mov	r3, #0	@ tmp130,
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	mov	r2, #1	@ tmp129,
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	mov	r1, #9	@ tmp137,
@ src/game/campaign.h:137: static void start_trip(volatile GameState *g) {
	push	{r4, lr}	@
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r2, [r0, #4]	@ tmp129, g_10(D)->phase
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r3, [r0, #8]	@ tmp130, g_10(D)->habitat
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r3, [r0, #12]	@ tmp130, g_10(D)->selection
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r3, [r0, #268]	@ tmp130, g_10(D)->badge_banner_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r3, [r0, #276]	@ tmp130, g_10(D)->sad_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r3, [r0, #280]	@ tmp130, g_10(D)->flock_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r3, [r0, #692]	@ tmp130, g_10(D)->energy_earned
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r3, [r0, #688]	@ tmp130, g_10(D)->productive_legs
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r1, [r0, #16]	@ tmp137, g_10(D)->energy
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #20]	@ tmp129, g_10(D)->day
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r3, [r0, #24]	@ tmp130, g_10(D)->time
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r3, [r0, #28]	@ tmp130, g_10(D)->score
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r3, [r0, #32]	@ tmp130, g_10(D)->seen
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r3, [r0, #36]	@ tmp130, g_10(D)->observations
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r3, [r0, #40]	@ tmp130, g_10(D)->message
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #52]	@ tmp130, g_10(D)->location
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #56]	@ tmp130, g_10(D)->alert
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #60]	@ tmp130, g_10(D)->focus_ticks
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #64]	@ tmp130, g_10(D)->focus_pos
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #68]	@ tmp130, g_10(D)->focus_dir
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r3, [r0, #72]	@ tmp130, g_10(D)->focus_misses
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r3, [r0, #76]	@ tmp130, g_10(D)->focus_stage
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r3, [r0, #80]	@ tmp130, g_10(D)->follow_left
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r3, [r0, #84]	@ tmp130, g_10(D)->stamps
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r3, [r0, #264]	@ tmp130, g_10(D)->earned_badges
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r3, [r0, #92]	@ tmp130, g_10(D)->airborne
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r3, [r0, #96]	@ tmp130, g_10(D)->flight_ticks
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #100]	@ tmp130, g_10(D)->bird_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #104]	@ tmp130, g_10(D)->bird_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #108]	@ tmp130, g_10(D)->camera_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #112]	@ tmp130, g_10(D)->camera_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #116]	@ tmp130, g_10(D)->flight_dx
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r3, [r0, #120]	@ tmp130, g_10(D)->flight_dy
@ src/game/campaign.h:139:     g->time_chain = g->flight_guard = 0;
	str	r3, [r0, #252]	@ tmp130, g_10(D)->flight_guard
@ src/game/campaign.h:139:     g->time_chain = g->flight_guard = 0;
	str	r3, [r0, #248]	@ tmp130, g_10(D)->time_chain
@ src/game/campaign.h:140:     g->trip_region = g->region;
	ldr	r2, [r0, #124]	@ _2, g_10(D)->region
@ src/game/campaign.h:140:     g->trip_region = g->region;
	str	r2, [r0, #212]	@ _2, g_10(D)->trip_region
@ src/game/expedition.h:96:     g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
	str	r3, [r0, #720]	@ tmp130, g_10(D)->deck_bonus
@ src/game/expedition.h:96:     g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
	str	r3, [r0, #708]	@ tmp130, g_10(D)->deck_stamps
@ src/game/expedition.h:96:     g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
	str	r3, [r0, #1436]	@ tmp130, g_10(D)->event_points
@ src/game/expedition.h:96:     g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
	str	r3, [r0, #768]	@ tmp130, g_10(D)->trail_solved
@ src/game/expedition.h:96:     g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
	str	r3, [r0, #776]	@ tmp130, g_10(D)->trip_marks
@ src/game/expedition.h:97:     g->deck_target=g->deck_hint=g->deck_hold=g->deck_last=0;
	str	r3, [r0, #712]	@ tmp130, g_10(D)->deck_last
@ src/game/expedition.h:97:     g->deck_target=g->deck_hint=g->deck_hold=g->deck_last=0;
	str	r3, [r0, #704]	@ tmp130, g_10(D)->deck_hold
@ src/game/expedition.h:97:     g->deck_target=g->deck_hint=g->deck_hold=g->deck_last=0;
	str	r3, [r0, #716]	@ tmp130, g_10(D)->deck_hint
@ src/game/expedition.h:97:     g->deck_target=g->deck_hint=g->deck_hold=g->deck_last=0;
	str	r3, [r0, #700]	@ tmp130, g_10(D)->deck_target
@ src/game/expedition.h:98:     if(g->region<REGION_COUNT) {
	ldr	r2, [r0, #124]	@ _20, g_10(D)->region
@ src/game/expedition.h:98:     if(g->region<REGION_COUNT) {
	cmp	r2, #11	@ _20,
@ src/game/campaign.h:137: static void start_trip(volatile GameState *g) {
	mov	r4, r0	@ g, tmp198
@ src/game/expedition.h:101:     } else g->weather=0;
	strhi	r3, [r0, #760]	@ tmp130, g_10(D)->weather
@ src/game/expedition.h:98:     if(g->region<REGION_COUNT) {
	bls	.L209		@,
.L205:
@ src/game/campaign.h:142:     if (g->region==SEA_MAP) {
	ldr	r3, [r4, #124]	@ _3, g_10(D)->region
@ src/game/campaign.h:142:     if (g->region==SEA_MAP) {
	cmp	r3, #12	@ _3,
	beq	.L210		@,
@ src/game/campaign.h:150:         g->phase = PLAY;
	mov	r2, #1	@ tmp192,
	str	r2, [r4, #4]	@ tmp192, g_10(D)->phase
@ src/game/campaign.h:152:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, .L211	@ tmp194,
@ src/game/campaign.h:152:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r2, [r4, #88]	@ _4, g_10(D)->random_state
@ src/game/campaign.h:152:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r3, .L211+4	@ tmp195,
	mla	r3, r1, r2, r3	@ _6, tmp194, _4, _6
@ src/game/campaign.h:152:         g->random_state=g->random_state*1664525u+1013904223u;
	str	r3, [r4, #88]	@ _6, g_10(D)->random_state
@ src/game/campaign.h:153:         if ((g->random_state>>24)<51) g->flock_ticks=96;
	ldr	r3, [r4, #88]	@ _7, g_10(D)->random_state
@ src/game/campaign.h:153:         if ((g->random_state>>24)<51) g->flock_ticks=96;
	cmp	r3, #855638016	@ _7,
@ src/game/campaign.h:153:         if ((g->random_state>>24)<51) g->flock_ticks=96;
	movcc	r3, #96	@ tmp197,
	strcc	r3, [r4, #280]	@ tmp197, g_10(D)->flock_ticks
@ src/game/campaign.h:155: }
	pop	{r4, lr}	@
	bx	lr	@
.L210:
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	mov	r3, #0	@ tmp176,
@ src/game/campaign.h:148:         for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
	mov	r2, #2	@ tmp186,
@ src/game/campaign.h:145:         g->phase=SEAWATCH;
	mov	ip, #15	@ tmp175,
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	mov	r0, #1	@ tmp177,
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	mov	r1, #24	@ tmp181,
@ src/game/campaign.h:145:         g->phase=SEAWATCH;
	str	ip, [r4, #4]	@ tmp175, g_10(D)->phase
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r3, [r4, #432]	@ tmp176, g_10(D)->scope
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r0, [r4, #436]	@ tmp177, g_10(D)->sea_day
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r3, [r4, #440]	@ tmp176, g_10(D)->sea_clock
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r3, [r4, #444]	@ tmp176, g_10(D)->sea_count
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r3, [r4, #448]	@ tmp176, g_10(D)->sea_best
@ src/game/campaign.h:146:         g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
	str	r1, [r4, #452]	@ tmp181, g_10(D)->sea_spawn
@ src/game/campaign.h:147:         g->sea_pan=0;g->sea_mark_ticks=0;g->sea_event=0;g->sea_event_clock=0;
	str	r3, [r4, #624]	@ tmp176, g_10(D)->sea_pan
@ src/game/campaign.h:147:         g->sea_pan=0;g->sea_mark_ticks=0;g->sea_event=0;g->sea_event_clock=0;
	str	r3, [r4, #456]	@ tmp176, g_10(D)->sea_mark_ticks
@ src/game/campaign.h:147:         g->sea_pan=0;g->sea_mark_ticks=0;g->sea_event=0;g->sea_event_clock=0;
	str	r3, [r4, #472]	@ tmp176, g_10(D)->sea_event
@ src/game/campaign.h:147:         g->sea_pan=0;g->sea_mark_ticks=0;g->sea_event=0;g->sea_event_clock=0;
	str	r3, [r4, #476]	@ tmp176, g_10(D)->sea_event_clock
@ src/game/campaign.h:148:         for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
	str	r2, [r4, #500]	@ tmp186, g_10(D)->flock[0].state
	str	r2, [r4, #524]	@ tmp186, g_10(D)->flock[1].state
	str	r2, [r4, #548]	@ tmp186, g_10(D)->flock[2].state
	str	r2, [r4, #572]	@ tmp186, g_10(D)->flock[3].state
	str	r2, [r4, #596]	@ tmp186, g_10(D)->flock[4].state
	str	r2, [r4, #620]	@ tmp186, g_10(D)->flock[5].state
@ src/game/campaign.h:155: }
	pop	{r4, lr}	@
	bx	lr	@
.L209:
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	ldr	r2, [r0, #124]	@ _21, g_10(D)->region
	add	r2, r0, r2, lsl #2	@ _103, g, _21,
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	ldr	r3, [r2, #1368]	@ _22, MEM <volatile uint32_t> [(volatile struct GameState *)_103 + 1368B]
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	add	r1, r3, #1	@ _23, _22,
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	and	r3, r3, #3	@ _24, _22,
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	str	r1, [r2, #1368]	@ _23, MEM <volatile uint32_t> [(volatile struct GameState *)_103 + 1368B]
@ src/game/expedition.h:99:         g->season=g->visits[g->region]++&3u;
	str	r3, [r0, #756]	@ _24, g_10(D)->season
@ src/game/expedition.h:100:         expedition_day(g);
	bl	expedition_day		@
	b	.L205		@
.L212:
	.align	2
.L211:
	.word	1664525
	.word	1013904223
	.size	start_trip, .-start_trip
	.align	2
	.syntax unified
	.arm
	.type	sea_board, %function
sea_board:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/guide_rules.h:33:     g->guide_step=g->reply=g->branch=0;
	mov	r2, #0	@ tmp116,
@ src/game/guide_rules.h:31: static void sea_board(volatile GameState *g) {
	push	{r4, lr}	@
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	mov	r1, #1	@ tmp120,
@ src/game/guide_rules.h:34:     g->region=SEA_MAP;
	mov	lr, #12	@ tmp119,
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	mov	ip, #9	@ tmp128,
@ src/game/guide_rules.h:32:     g->sea_route=g->reply; /* only the displayed choice is committed */
	ldr	r4, [r0, #336]	@ _1, g_3(D)->reply
@ src/game/guide_rules.h:32:     g->sea_route=g->reply; /* only the displayed choice is committed */
	str	r4, [r0, #468]	@ _1, g_3(D)->sea_route
@ src/game/guide_rules.h:33:     g->guide_step=g->reply=g->branch=0;
	str	r2, [r0, #340]	@ tmp116, g_3(D)->branch
@ src/game/guide_rules.h:33:     g->guide_step=g->reply=g->branch=0;
	str	r2, [r0, #336]	@ tmp116, g_3(D)->reply
@ src/game/guide_rules.h:33:     g->guide_step=g->reply=g->branch=0;
	str	r2, [r0, #332]	@ tmp116, g_3(D)->guide_step
@ src/game/guide_rules.h:34:     g->region=SEA_MAP;
	str	lr, [r0, #124]	@ tmp119, g_3(D)->region
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r1, [r0, #4]	@ tmp120, g_3(D)->phase
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r2, [r0, #8]	@ tmp116, g_3(D)->habitat
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r2, [r0, #12]	@ tmp116, g_3(D)->selection
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #268]	@ tmp116, g_3(D)->badge_banner_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #276]	@ tmp116, g_3(D)->sad_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #280]	@ tmp116, g_3(D)->flock_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #692]	@ tmp116, g_3(D)->energy_earned
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #688]	@ tmp116, g_3(D)->productive_legs
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	ip, [r0, #16]	@ tmp128, g_3(D)->energy
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r1, [r0, #20]	@ tmp120, g_3(D)->day
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #24]	@ tmp116, g_3(D)->time
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #28]	@ tmp116, g_3(D)->score
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #32]	@ tmp116, g_3(D)->seen
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r2, [r0, #36]	@ tmp116, g_3(D)->observations
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r2, [r0, #40]	@ tmp116, g_3(D)->message
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #52]	@ tmp116, g_3(D)->location
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #56]	@ tmp116, g_3(D)->alert
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #60]	@ tmp116, g_3(D)->focus_ticks
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #64]	@ tmp116, g_3(D)->focus_pos
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #68]	@ tmp116, g_3(D)->focus_dir
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #72]	@ tmp116, g_3(D)->focus_misses
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #76]	@ tmp116, g_3(D)->focus_stage
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #80]	@ tmp116, g_3(D)->follow_left
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #84]	@ tmp116, g_3(D)->stamps
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #264]	@ tmp116, g_3(D)->earned_badges
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #92]	@ tmp116, g_3(D)->airborne
@ src/game/guide_rules.h:37: }
	pop	{r4, lr}	@
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #96]	@ tmp116, g_3(D)->flight_ticks
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #100]	@ tmp116, g_3(D)->bird_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #104]	@ tmp116, g_3(D)->bird_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #108]	@ tmp116, g_3(D)->camera_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #112]	@ tmp116, g_3(D)->camera_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #116]	@ tmp116, g_3(D)->flight_dx
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #120]	@ tmp116, g_3(D)->flight_dy
@ src/game/guide_rules.h:36:     start_trip(g);
	b	start_trip		@
	.size	sea_board, .-sea_board
	.align	2
	.syntax unified
	.arm
	.type	finish_briefing, %function
finish_briefing:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r2, [r0, #212]	@ _1, g_17(D)->trip_region
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r3, [r0, #124]	@ _2, g_17(D)->region
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	cmp	r2, r3	@ _1, _2
@ src/game/guide_rules.h:15:     else g->phase = PLAY;
	moveq	r3, #1	@ tmp135,
@ src/game/guide_rules.h:13: static void finish_briefing(volatile GameState *g, int heard_lead) {
	push	{r4, r5, r6, lr}	@
@ src/game/guide_rules.h:13: static void finish_briefing(volatile GameState *g, int heard_lead) {
	mov	r4, r0	@ g, tmp151
	mov	r5, r1	@ heard_lead, tmp152
@ src/game/guide_rules.h:15:     else g->phase = PLAY;
	streq	r3, [r0, #4]	@ tmp135, g_17(D)->phase
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	blne	start_trip		@
.L217:
@ src/game/guide_rules.h:16:     if (heard_lead) {
	cmp	r5, #0	@ heard_lead,
	beq	.L218		@,
@ src/game/guide_rules.h:21:         unsigned target = guide_subject(g->region,g->branch);
	ldr	r2, [r4, #124]	@ _3, g_17(D)->region
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	ldr	r3, .L223	@ tmp136,
@ src/game/guide_rules.h:21:         unsigned target = guide_subject(g->region,g->branch);
	ldr	r1, [r4, #340]	@ _4, g_17(D)->branch
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	add	r2, r3, r2, lsl #1	@ tmp138, tmp136, _3,
	add	r2, r2, r1	@ tmp139, tmp138, _4
@ src/game/guide_rules.h:25:         g->guide_seen |= 1u<<g->region;
	mov	r1, #1	@ tmp147,
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	ldrb	r2, [r2, #1456]	@ zero_extendqisi2	@ _31, subjects[_3][_4]
@ src/game/guide_rules.h:22:         g->habitat = slot_habitat[target];
	add	r3, r3, r2	@ tmp142, tmp136, _31
	ldrb	r2, [r3, #1484]	@ zero_extendqisi2	@ _6, slot_habitat[_31]
@ src/game/guide_rules.h:23:         g->selection = slot_index[target];
	ldrb	r3, [r3, #1496]	@ zero_extendqisi2	@ _8, slot_index[_31]
@ src/game/guide_rules.h:22:         g->habitat = slot_habitat[target];
	str	r2, [r4, #8]	@ _6, g_17(D)->habitat
@ src/game/guide_rules.h:23:         g->selection = slot_index[target];
	str	r3, [r4, #12]	@ _8, g_17(D)->selection
@ src/game/guide_rules.h:24:         g->friends[g->region]|=1;
	ldr	r3, [r4, #124]	@ _24, g_17(D)->region
	add	r3, r4, r3, lsl #2	@ _33, g, _24,
@ src/game/guide_rules.h:24:         g->friends[g->region]|=1;
	ldr	r2, [r3, #1320]	@ _9, MEM <volatile uint32_t> [(volatile struct GameState *)_33 + 1320B]
@ src/game/guide_rules.h:24:         g->friends[g->region]|=1;
	orr	r2, r2, r1	@ _10, _9,
	str	r2, [r3, #1320]	@ _10, MEM <volatile uint32_t> [(volatile struct GameState *)_33 + 1320B]
@ src/game/guide_rules.h:25:         g->guide_seen |= 1u<<g->region;
	ldr	r2, [r4, #124]	@ _11, g_17(D)->region
@ src/game/guide_rules.h:25:         g->guide_seen |= 1u<<g->region;
	ldr	r3, [r4, #348]	@ _12, g_17(D)->guide_seen
@ src/game/guide_rules.h:25:         g->guide_seen |= 1u<<g->region;
	orr	r3, r3, r1, lsl r2	@ _13, _12, tmp147,
	str	r3, [r4, #348]	@ _13, g_17(D)->guide_seen
.L218:
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	mov	r3, #0	@ tmp148,
	str	r3, [r4, #340]	@ tmp148, g_17(D)->branch
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r3, [r4, #336]	@ tmp148, g_17(D)->reply
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r3, [r4, #332]	@ tmp148, g_17(D)->guide_step
@ src/game/guide_rules.h:28: }
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L224:
	.align	2
.L223:
	.word	.LANCHOR0
	.size	finish_briefing, .-finish_briefing
	.align	2
	.syntax unified
	.arm
	.type	plan_options.part.0, %function
plan_options.part.0:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 1456
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/expedition.h:173:     unsigned options=0;
	mov	r2, #0	@ <retval>,
@ src/game/expedition.h:169: unsigned plan_options(const volatile GameState *g) {
	push	{r4, r5, r6, r7, r8, r9, r10, fp, lr}	@
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	mov	r8, #1	@ tmp259,
@ src/game/expedition.h:169: unsigned plan_options(const volatile GameState *g) {
	sub	sp, sp, #1456	@,,
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	ldr	r3, [r0, #124]	@ _2, g_1(D)->region
@ src/game/expedition.h:169: unsigned plan_options(const volatile GameState *g) {
	sub	sp, sp, #4	@,,
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	str	r3, [sp, #140]	@ _2, copy.region
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	ldr	r3, [r0, #240]	@ _3, g_1(D)->assist
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	str	r3, [sp, #256]	@ _3, copy.assist
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	ldr	r3, [r0, #244]	@ _4, g_1(D)->tide_pass
@ src/game/expedition.h:173:     unsigned options=0;
	str	r2, [sp, #12]	@ <retval>, %sfp
@ src/game/expedition.h:176:         unsigned a=i/3,b=j/3;
	ldr	fp, .L255	@ tmp251,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r1, .L255+4	@ tmp261,
@ src/game/expedition.h:172:     copy.region=g->region;copy.assist=g->assist;copy.tide_pass=g->tide_pass;
	str	r3, [sp, #260]	@ _4, copy.tide_pass
.L226:
@ src/game/expedition.h:176:         unsigned a=i/3,b=j/3;
	umull	r3, ip, fp, r2	@ tmp273, tmp250, tmp251, i
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	lsl	lr, r8, r2	@ _8, tmp259, i
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	mov	r3, #0	@ j,
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	str	lr, [sp, #4]	@ _8, %sfp
@ src/game/expedition.h:176:         unsigned a=i/3,b=j/3;
	lsr	r10, ip, #1	@ a, tmp250,
	b	.L240		@
.L228:
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	add	ip, ip, ip, lsl #1	@ tmp256, _19, _19,
	add	ip, r1, ip, lsl #3	@ tmp213, tmp261, tmp256,
	ldr	r4, [ip, #412]	@ _23, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_19].cost
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	cmp	r4, #3	@ _23,
	beq	.L253		@,
.L229:
@ src/game/expedition.h:179:         copy.location=g->location;copy.alert=g->alert;copy.habitat=a;
	ldr	r6, [r0, #52]	@ _26, g_1(D)->location
@ src/game/expedition.h:179:         copy.location=g->location;copy.alert=g->alert;copy.habitat=a;
	ldr	ip, [r0, #56]	@ _27, g_1(D)->alert
@ src/game/campaign.h:30:     if (g->assist) return 0;
	ldr	r7, [sp, #256]	@ _28, MEM[(const volatile struct GameState *)&copy].assist
@ src/game/campaign.h:30:     if (g->assist) return 0;
	cmp	r7, #0	@ _28,
@ src/game/expedition.h:179:         copy.location=g->location;copy.alert=g->alert;copy.habitat=a;
	str	r10, [sp, #24]	@ a, copy.habitat
@ src/game/expedition.h:179:         copy.location=g->location;copy.alert=g->alert;copy.habitat=a;
	str	r6, [sp, #68]	@ _26, copy.location
@ src/game/expedition.h:179:         copy.location=g->location;copy.alert=g->alert;copy.habitat=a;
	str	ip, [sp, #72]	@ _27, copy.alert
@ src/game/campaign.h:30:     if (g->assist) return 0;
	bne	.L231		@,
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	r9, [sp, #140]	@ _69, MEM[(const volatile struct GameState *)&copy].region
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	r5, [sp, #68]	@ _71, MEM[(const volatile struct GameState *)&copy].location
	mov	r7, r5	@ _71, _71
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	mov	r5, r9	@ tmp223, _69
	str	r9, [sp, #8]	@ _69, %sfp
	umull	r9, r5, fp, r5	@ tmp270, tmp223, tmp251, tmp223
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	r9, [sp, #24]	@ _72, MEM[(const volatile struct GameState *)&copy].habitat
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	cmp	r7, r9	@ _71, _72
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	lsr	r5, r5, #1	@ district, tmp223,
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	beq	.L232		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r5, #1	@ district,
	beq	.L243		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	ldr	r9, [sp, #8]	@ _69, %sfp
	cmp	r9, #2	@ _69,
	bhi	.L233		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	ldr	r5, [sp, #260]	@ _73, MEM[(const volatile struct GameState *)&copy].tide_pass
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r5, #0	@ _73,
	beq	.L233		@,
.L243:
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	mov	r5, lr	@ _37, _20
.L231:
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	cmp	r10, r6	@ a, _26
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	movne	lr, #1	@ iftmp.22_33,
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	bne	.L234		@,
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	cmp	ip, #1	@ _27,
	movcs	ip, #1	@ _32,
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	add	lr, ip, #1	@ iftmp.22_33, _32,
.L234:
@ src/game/expedition.h:176:         unsigned a=i/3,b=j/3;
	umull	r6, ip, fp, r3	@ tmp271, tmp233, tmp251, j
@ src/game/expedition.h:181:         copy.alert=copy.location==a?(copy.alert<2?copy.alert+1:2):1;
	str	lr, [sp, #72]	@ iftmp.22_33, copy.alert
@ src/game/campaign.h:30:     if (g->assist) return 0;
	ldr	lr, [sp, #256]	@ _35, MEM[(const volatile struct GameState *)&copy].assist
@ src/game/expedition.h:176:         unsigned a=i/3,b=j/3;
	lsr	ip, ip, #1	@ b, tmp233,
@ src/game/campaign.h:30:     if (g->assist) return 0;
	cmp	lr, #0	@ _35,
@ src/game/expedition.h:182:         copy.location=a;copy.habitat=b;
	str	r10, [sp, #68]	@ a, copy.location
@ src/game/expedition.h:182:         copy.location=a;copy.habitat=b;
	str	ip, [sp, #24]	@ b, copy.habitat
@ src/game/campaign.h:30:     if (g->assist) return 0;
	bne	.L235		@,
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	r6, [sp, #140]	@ _83, MEM[(const volatile struct GameState *)&copy].region
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	umull	r9, lr, fp, r6	@ tmp272, tmp238, tmp251, _83
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	r7, [sp, #68]	@ _85, MEM[(const volatile struct GameState *)&copy].location
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	r9, [sp, #24]	@ _86, MEM[(const volatile struct GameState *)&copy].habitat
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	cmp	r7, r9	@ _85, _86
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	lsr	lr, lr, #1	@ district, tmp238,
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	beq	.L236		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	lr, #1	@ district,
	beq	.L251		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r6, #2	@ _83,
	bhi	.L238		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	ldr	lr, [sp, #260]	@ _87, MEM[(const volatile struct GameState *)&copy].tide_pass
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	lr, #0	@ _87,
	bne	.L251		@,
.L238:
@ src/game/campaign.h:34:         return base + 1;
	add	r4, r4, #1	@ _88, _23,
.L251:
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	add	r5, r5, r4	@ _37, _37, _88
.L235:
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	ldr	lr, [r0, #16]	@ _40, g_1(D)->energy
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	cmp	lr, r5	@ _40, _37
	bcc	.L230		@,
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	cmp	r10, ip	@ a, b
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	movne	ip, #8	@ iftmp.23_41,
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	ldr	lr, [sp, #12]	@ <retval>, %sfp
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	lsleq	ip, r8, r10	@ iftmp.23_41, tmp259, a
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	orr	ip, lr, ip	@ <retval>, <retval>, iftmp.23_41
	str	ip, [sp, #12]	@ <retval>, %sfp
.L230:
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	add	r3, r3, #1	@ j, j,
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	cmp	r3, #9	@ j,
	beq	.L254		@,
.L240:
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	cmp	r2, r3	@ i, j
	beq	.L230		@,
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	ldr	lr, [sp, #4]	@ _8, %sfp
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	ldr	ip, [r0, #32]	@ _7, g_1(D)->seen
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	orr	r5, lr, r8, lsl r3	@ _10, _8, tmp259,
@ src/game/expedition.h:175:         if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
	ands	r5, r5, ip	@ _37, _10, _7
	bne	.L230		@,
@ src/game/expedition.h:177:         const Bird *p=&birds[region_species(g->region,i)],*q=&birds[region_species(g->region,j)];
	ldr	lr, [r0, #124]	@ _14, g_1(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	add	lr, lr, lr, lsl #3	@ tmp180, _14, _14,
	add	lr, r1, lr	@ tmp181, tmp261, tmp180
	add	lr, lr, r2	@ tmp182, tmp181, i
	ldrb	r4, [lr, #1336]	@ zero_extendqisi2	@ _16, visits[_14][i_31]
@ src/game/expedition.h:177:         const Bird *p=&birds[region_species(g->region,i)],*q=&birds[region_species(g->region,j)];
	ldr	ip, [r0, #124]	@ _17, g_1(D)->region
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	add	r4, r4, r4, lsl #1	@ tmp257, _16, _16,
	add	r4, r1, r4, lsl #3	@ tmp198, tmp261, tmp257,
	ldr	lr, [r4, #412]	@ _20, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].cost
@ src/game/species_data.h:64:     return visits[region][slot];
	add	ip, ip, ip, lsl #3	@ tmp188, _17, _17,
	add	ip, r1, ip	@ tmp189, tmp261, tmp188
	add	ip, ip, r3	@ tmp190, tmp189, j
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	cmp	lr, #3	@ _20,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldrb	ip, [ip, #1336]	@ zero_extendqisi2	@ _19, visits[_17][j_47]
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	bne	.L228		@,
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	ldr	r6, [r4, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	ldr	r4, [r0, #24]	@ _22, g_1(D)->time
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	cmp	r6, r4	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred, _22
	beq	.L228		@,
	b	.L230		@
.L253:
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	ldr	r6, [ip, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_19].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_19].preferred
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	ldr	ip, [r0, #24]	@ _25, g_1(D)->time
@ src/game/expedition.h:178:         if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
	cmp	r6, ip	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_19].preferred, _25
	beq	.L229		@,
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	add	r3, r3, #1	@ j, j,
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	cmp	r3, #9	@ j,
	bne	.L240		@,
.L254:
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	add	r2, r2, #1	@ i, i,
@ src/game/expedition.h:174:     for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
	cmp	r2, #9	@ i,
	bne	.L226		@,
@ src/game/expedition.h:186: }
	ldr	r0, [sp, #12]	@, %sfp
	add	sp, sp, #1456	@,,
	add	sp, sp, #4	@,,
	@ sp needed	@
	pop	{r4, r5, r6, r7, r8, r9, r10, fp, lr}	@
	bx	lr	@
.L233:
@ src/game/campaign.h:34:         return base + 1;
	add	r5, lr, #1	@ _37, _20,
	b	.L231		@
.L236:
@ src/game/campaign.h:36:     unsigned alert = g->alert;
	ldr	r6, [sp, #72]	@ alert, MEM[(const volatile struct GameState *)&copy].alert
@ src/game/campaign.h:37:     if (district == 2 && alert) alert--;
	sub	r7, lr, #2	@, _96,
	rsbs	lr, r7, #0	@ _96,,
	adc	lr, lr, r7	@ _96, _96,
	cmp	r6, #0	@ alert,
	moveq	lr, #0	@ _96,
	sub	r6, r6, lr	@ _82, alert, _96
@ src/game/campaign.h:38:     return base + alert;
	add	r6, r6, r4	@ _95, _82, _23
@ src/game/expedition.h:183:         if(cost+campaign_cost(&copy,q->cost)<=g->energy)options|=1u<<(a==b?a:3);
	add	r5, r5, r6	@ _37, _37, _95
@ src/game/campaign.h:38:     return base + alert;
	b	.L235		@
.L232:
@ src/game/campaign.h:36:     unsigned alert = g->alert;
	ldr	r7, [sp, #72]	@ alert, MEM[(const volatile struct GameState *)&copy].alert
@ src/game/campaign.h:37:     if (district == 2 && alert) alert--;
	sub	r9, r5, #2	@, _30,
	rsbs	r5, r9, #0	@ _30,,
	adc	r5, r5, r9	@ _30, _30,
	cmp	r7, #0	@ alert,
	moveq	r5, #0	@ _30,
	sub	r5, r7, r5	@ _52, alert, _30
@ src/game/campaign.h:38:     return base + alert;
	add	r5, r5, lr	@ _37, _52, _20
	b	.L231		@
.L256:
	.align	2
.L255:
	.word	-1431655765
	.word	.LANCHOR0
	.size	plan_options.part.0, .-plan_options.part.0
	.align	2
	.syntax unified
	.arm
	.type	deck_mark, %function
deck_mark:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	push	{r4, r5, r6, r7, r8, r9, r10, lr}	@
@ src/game/expedition.h:65: static void deck_mark(volatile GameState *g,unsigned i) {
	mov	r4, r1	@ i, tmp313
@ src/game/expedition.h:66:     unsigned id=g->flock[i].species;
	add	r3, r1, r1, lsl #1	@ tmp211, i, i,
	add	r3, r0, r3, lsl #3	@ tmp213, g, tmp211,
	ldr	r1, [r3, #496]	@ id, g_55(D)->flock[i_56(D)].species
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	ldr	r2, [r0, #468]	@ _1, g_55(D)->sea_route
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	cmp	r2, #0	@ _1,
@ src/game/expedition.h:66:     unsigned id=g->flock[i].species;
	lsl	r7, r4, #1	@ tmp311, i,
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	beq	.L258		@,
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	ldr	ip, [r0, #700]	@ _2, g_55(D)->deck_target
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	add	r2, r4, #1	@ _3, i,
@ src/game/expedition.h:67:     int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
	cmp	ip, r2	@ _2, _3
	beq	.L290		@,
.L258:
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	add	r2, r7, r4	@ tmp297, tmp311, i
	add	r2, r0, r2, lsl #3	@ tmp299, g, tmp297,
	ldr	r3, [r2, #480]	@ _65, g_55(D)->flock[i_56(D)].x
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	ldr	ip, [r0, #624]	@ _43, g_55(D)->sea_pan
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	asr	r3, r3, #4	@ _47, _65,
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	sub	r3, r3, #120	@ _46, _47,
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	sub	r3, r3, ip	@ x, _46, _43
@ src/game/expedition.h:70:     int center=x*x+y*y<14*14;
	mov	ip, r3	@ _107, x
	mul	ip, r3, ip	@ _107, x, _107
@ src/game/expedition.h:69:     int y=(int)g->flock[i].y-SEA_CENTER_Y;
	ldr	r2, [r2, #484]	@ _100, g_55(D)->flock[i_56(D)].y
@ src/game/expedition.h:69:     int y=(int)g->flock[i].y-SEA_CENTER_Y;
	sub	r2, r2, #80	@ y, _100,
@ src/game/expedition.h:70:     int center=x*x+y*y<14*14;
	mov	r3, ip	@ _107, _107
@ src/game/expedition.h:70:     int center=x*x+y*y<14*14;
	mov	ip, r2	@ _12, y
	mov	lr, #0	@ iftmp.106_120,
	mla	ip, r2, ip, r3	@ _12, y, _12, _107
	mov	r2, ip	@ _12, _12
@ src/game/expedition.h:71:     unsigned bonus=0;
	mov	ip, lr	@ bonus, iftmp.106_120
.L260:
@ src/game/expedition.h:75:     if(g->squad) {
	ldr	r3, [r0, #696]	@ _15, g_55(D)->squad
@ src/game/expedition.h:75:     if(g->squad) {
	cmp	r3, #0	@ _15,
	beq	.L261		@,
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	ldr	r3, [r0, #436]	@ _16, g_55(D)->sea_day
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	sub	r5, r3, #1	@, _16,
	rsbs	r3, r5, #0	@ _114,,
	adc	r3, r3, r5	@ _114, _114,
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	cmp	r2, #195	@ _12,
	movgt	r6, #0	@ _111,
	movle	r6, #1	@ _111,
@ src/game/rules.c:12:     if(species>=SPECIES_COUNT)return 0;
	cmp	r1, #38	@ id,
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	movhi	r5, #16	@ iftmp.109_42,
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	lsl	r3, r3, #1	@ _116, _114,
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	lsl	r6, r6, #2	@ _113, _111,
@ src/game/rules.c:12:     if(species>=SPECIES_COUNT)return 0;
	bhi	.L262		@,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	cmp	r1, #31	@ id,
	bls	.L291		@,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	mov	r9, #1	@ tmp246,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ldr	r5, [r0, #680]	@ _95, MEM[(const volatile struct GameState *)g_55(D)].atlas_high
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	sub	r8, r1, #32	@ _96, id,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ands	r5, r5, r9, lsl r8	@, tmp315, _95, tmp246,
	movne	r5, r9	@ _99,
	moveq	r5, #0	@ _99,
.L264:
@ src/game/expedition.h:76:         unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
	lsl	r5, r5, #4	@ _108, _99,
	eor	r5, r5, #16	@ iftmp.109_42, _108,
.L262:
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	add	r7, r7, r4	@ tmp253, tmp311, i
	add	r7, r0, r7, lsl #3	@ tmp255, g, tmp253,
	ldr	r4, [r7, #488]	@ _20, g_55(D)->flock[i_56(D)].size
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	sub	r8, r4, #2	@, _20,
	rsbs	r4, r8, #0	@ _63,,
	adc	r4, r4, r8	@ _63, _63,
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	ldr	r8, [r0, #436]	@ _22, g_55(D)->sea_day
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	ldr	r7, [r7, #488]	@ _24, g_55(D)->flock[i_56(D)].size
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	sub	r9, r8, #3	@, _22,
	rsbs	r8, r9, #0	@ _18,,
	adc	r8, r8, r9	@ _18, _18,
@ src/game/expedition.h:77:             (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
	rsbs	r7, r7, #1	@ _50, _24,
	movcc	r7, #0	@ _50,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	orr	r3, r3, r4, lsl #5	@ _74, _116, _63,
	orr	r3, r3, r8, lsl #6	@ _39, _74, _18,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	ldr	r4, .L292	@ tmp275,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	orr	r3, r3, r7, lsl #7	@ _121, _39, _50,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	add	r7, r1, r1, lsl #1	@ tmp278, id, id,
	add	r4, r4, r7, lsl #3	@ tmp280, tmp275, tmp278,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	ldr	r4, [r4, #412]	@ birds[id_57].cost, birds[id_57].cost
	sub	r10, r4, #3	@, birds[id_57].cost,
	rsbs	r4, r10, #0	@ _87,,
	adc	r4, r4, r10	@ _87, _87,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	orr	r3, r3, r4, lsl #9	@ _122, _121, _87,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	ldr	r4, [r0, #468]	@ _29, g_55(D)->sea_route
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	cmp	r4, #0	@ _29,
	moveq	r4, #1024	@ iftmp.115_48,
	movne	r4, #2048	@ iftmp.115_48,
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	orr	r3, r3, lr, lsl #8	@ _123, _122, iftmp.106_120,
	orr	r3, r3, r6	@ _124, _123, _113
	orr	r3, r3, r5	@ _28, _124, iftmp.109_42
@ src/game/expedition.h:78:             (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
	orr	r3, r3, r4	@ _30, _28, iftmp.115_48
@ src/game/expedition.h:79:         bonus+=rules_count(match&g->squad);
	ldr	r4, [r0, #696]	@ _31, g_55(D)->squad
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	ands	r3, r3, r4	@ bits, _30, _31
	beq	.L261		@,
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r4, #0	@ n,
.L267:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r5, r3, #1	@ _73, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r4, r4, r5	@ n, n, _73
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L267		@,
@ src/game/expedition.h:79:         bonus+=rules_count(match&g->squad);
	add	ip, ip, r4	@ bonus, bonus, n
.L261:
@ src/game/expedition.h:81:     g->score+=bonus;g->deck_bonus+=bonus;
	ldr	r3, [r0, #28]	@ _33, g_55(D)->score
@ src/game/expedition.h:81:     g->score+=bonus;g->deck_bonus+=bonus;
	add	r3, r3, ip	@ _34, _33, bonus
	str	r3, [r0, #28]	@ _34, g_55(D)->score
@ src/game/expedition.h:81:     g->score+=bonus;g->deck_bonus+=bonus;
	ldr	r3, [r0, #720]	@ _35, g_55(D)->deck_bonus
@ src/game/expedition.h:82:     remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1);
	cmp	lr, #0	@ iftmp.106_120,
@ src/game/expedition.h:81:     g->score+=bonus;g->deck_bonus+=bonus;
	add	r3, r3, ip	@ _36, _35, bonus
	str	r3, [r0, #720]	@ _36, g_55(D)->deck_bonus
@ src/game/expedition.h:82:     remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1);
	movne	r3, #3	@ iftmp.116_49,
@ src/game/expedition.h:82:     remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1);
	bne	.L268		@,
@ src/game/expedition.h:82:     remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1);
	cmp	r2, #195	@ _12,
	movgt	r3, #1	@ iftmp.116_49,
	movle	r3, #2	@ iftmp.116_49,
.L268:
@ src/game/expedition.h:82:     remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1);
	mov	r2, #3	@,
	bl	remember_photo		@
@ src/game/expedition.h:83:     g->deck_target=g->deck_hold=g->deck_hint=0;
	mov	r3, #0	@ tmp292,
@ src/game/expedition.h:84: }
	pop	{r4, r5, r6, r7, r8, r9, r10, lr}	@
@ src/game/expedition.h:83:     g->deck_target=g->deck_hold=g->deck_hint=0;
	str	r3, [r0, #716]	@ tmp292, g_55(D)->deck_hint
@ src/game/expedition.h:83:     g->deck_target=g->deck_hold=g->deck_hint=0;
	str	r3, [r0, #704]	@ tmp292, g_55(D)->deck_hold
@ src/game/expedition.h:83:     g->deck_target=g->deck_hold=g->deck_hint=0;
	str	r3, [r0, #700]	@ tmp292, g_55(D)->deck_target
@ src/game/expedition.h:84: }
	bx	lr	@
.L290:
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	ldr	r2, [r0, #624]	@ _77, MEM[(const volatile struct GameState *)g_55(D)].sea_pan
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	ldr	ip, [r0, #1432]	@ _78, MEM[(const volatile struct GameState *)g_55(D)].deck_origin
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	sub	r2, r2, ip	@ dx, _77, _78
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	ip, [r0, #700]	@ _80, MEM[(const volatile struct GameState *)g_55(D)].deck_target
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	cmp	ip, #0	@ _80,
	beq	.L258		@,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	lr, [r0, #704]	@ _81, MEM[(const volatile struct GameState *)g_55(D)].deck_hold
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	ip, [r0, #696]	@ _82, MEM[(const volatile struct GameState *)g_55(D)].squad
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	tst	ip, #8	@ _82,
	moveq	ip, #24	@ iftmp.20_84,
	movne	ip, #18	@ iftmp.20_84,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	cmp	lr, ip	@ _81, iftmp.20_84
	bcc	.L258		@,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	add	r2, r2, #5	@ _86, dx,
@ src/game/expedition.h:72:     if(track) {
	cmp	r2, #10	@ _86,
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	ldr	r2, [r3, #480]	@ _5, g_55(D)->flock[i_56(D)].x
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	ldr	ip, [r0, #624]	@ _8, g_55(D)->sea_pan
@ src/game/expedition.h:69:     int y=(int)g->flock[i].y-SEA_CENTER_Y;
	ldr	r3, [r3, #484]	@ _9, g_55(D)->flock[i_56(D)].y
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	asr	r2, r2, #4	@ _6, _5,
@ src/game/expedition.h:69:     int y=(int)g->flock[i].y-SEA_CENTER_Y;
	sub	r3, r3, #80	@ y, _9,
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	sub	r2, r2, #120	@ _7, _6,
@ src/game/expedition.h:68:     int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
	sub	r2, r2, ip	@ x, _7, _8
@ src/game/expedition.h:70:     int center=x*x+y*y<14*14;
	mov	ip, r3	@ _11, y
	mul	ip, r3, ip	@ _11, y, _11
	mov	r3, ip	@ _11, _11
@ src/game/expedition.h:70:     int center=x*x+y*y<14*14;
	mov	ip, r2	@ _12, x
	mla	ip, r2, ip, r3	@ _12, x, _12, _11
	movls	lr, #0	@ iftmp.106_120,
	mov	r2, ip	@ _12, _12
@ src/game/expedition.h:73:         g->deck_stamps++;g->deck_last=72;bonus=6;
	movhi	ip, #72	@ tmp234,
@ src/game/expedition.h:73:         g->deck_stamps++;g->deck_last=72;bonus=6;
	ldrhi	r3, [r0, #708]	@ _13, g_55(D)->deck_stamps
@ src/game/expedition.h:73:         g->deck_stamps++;g->deck_last=72;bonus=6;
	addhi	r3, r3, #1	@ _14, _13,
	strhi	r3, [r0, #708]	@ _14, g_55(D)->deck_stamps
@ src/game/expedition.h:73:         g->deck_stamps++;g->deck_last=72;bonus=6;
	movhi	lr, #1	@ iftmp.106_120,
	strhi	ip, [r0, #712]	@ tmp234, g_55(D)->deck_last
@ src/game/expedition.h:71:     unsigned bonus=0;
	movls	ip, lr	@ bonus, iftmp.106_120
@ src/game/expedition.h:73:         g->deck_stamps++;g->deck_last=72;bonus=6;
	movhi	ip, #6	@ bonus,
	b	.L260		@
.L291:
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	mov	r8, #1	@ tmp240,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	ldr	r5, [r0, #144]	@ _88, MEM[(const volatile struct GameState *)g_55(D)].atlas_seen
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	ands	r5, r5, r8, lsl r1	@, tmp314, _88, tmp240,
	movne	r5, r8	@ _99,
	moveq	r5, #0	@ _99,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	b	.L264		@
.L293:
	.align	2
.L292:
	.word	.LANCHOR0
	.size	deck_mark, .-deck_mark
	.align	2
	.syntax unified
	.arm
	.type	sea_finish_session, %function
sea_finish_session:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:193:     g->deck_target=g->deck_hold=g->deck_hint=g->deck_last=0;
	mov	r3, #0	@ tmp156,
	str	r3, [r0, #712]	@ tmp156, g_33(D)->deck_last
@ src/game/rules.c:193:     g->deck_target=g->deck_hold=g->deck_hint=g->deck_last=0;
	str	r3, [r0, #716]	@ tmp156, g_33(D)->deck_hint
@ src/game/rules.c:193:     g->deck_target=g->deck_hold=g->deck_hint=g->deck_last=0;
	str	r3, [r0, #704]	@ tmp156, g_33(D)->deck_hold
@ src/game/rules.c:193:     g->deck_target=g->deck_hold=g->deck_hint=g->deck_last=0;
	str	r3, [r0, #700]	@ tmp156, g_33(D)->deck_target
@ src/game/rules.c:194:     if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
	ldr	r2, [r0, #444]	@ _1, g_33(D)->sea_count
@ src/game/rules.c:194:     if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
	ldr	r3, [r0, #448]	@ _2, g_33(D)->sea_best
@ src/game/rules.c:194:     if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
	cmp	r2, r3	@ _1, _2
@ src/game/rules.c:194:     if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
	ldrhi	r3, [r0, #444]	@ _3, g_33(D)->sea_count
@ src/game/rules.c:194:     if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
	strhi	r3, [r0, #448]	@ _3, g_33(D)->sea_best
@ src/game/rules.c:195:     if(g->sea_count)g->productive_legs++;
	ldr	r3, [r0, #444]	@ _4, g_33(D)->sea_count
@ src/game/rules.c:195:     if(g->sea_count)g->productive_legs++;
	cmp	r3, #0	@ _4,
@ src/game/rules.c:195:     if(g->sea_count)g->productive_legs++;
	ldrne	r3, [r0, #688]	@ _5, g_33(D)->productive_legs
@ src/game/rules.c:195:     if(g->sea_count)g->productive_legs++;
	addne	r3, r3, #1	@ _6, _5,
	strne	r3, [r0, #688]	@ _6, g_33(D)->productive_legs
@ src/game/rules.c:196:     g->sea_day++;
	ldr	r3, [r0, #436]	@ _7, g_33(D)->sea_day
@ src/game/rules.c:196:     g->sea_day++;
	add	r3, r3, #1	@ _8, _7,
	str	r3, [r0, #436]	@ _8, g_33(D)->sea_day
@ src/game/rules.c:197:     if (g->productive_legs>=2 && !g->sea_gift) {
	ldr	r3, [r0, #688]	@ _9, g_33(D)->productive_legs
@ src/game/rules.c:197:     if (g->productive_legs>=2 && !g->sea_gift) {
	cmp	r3, #1	@ _9,
	bls	.L299		@,
@ src/game/rules.c:197:     if (g->productive_legs>=2 && !g->sea_gift) {
	ldr	r3, [r0, #464]	@ i, g_33(D)->sea_gift
@ src/game/rules.c:197:     if (g->productive_legs>=2 && !g->sea_gift) {
	cmp	r3, #0	@ i,
	beq	.L315		@,
.L299:
@ src/game/rules.c:201:     if (g->sea_day>SEA_SESSIONS) {
	ldr	r3, [r0, #436]	@ _13, g_33(D)->sea_day
@ src/game/rules.c:201:     if (g->sea_day>SEA_SESSIONS) {
	cmp	r3, #3	@ _13,
	bls	.L301		@,
@ src/game/rules.c:202:         if(g->productive_legs==SEA_SESSIONS) g->cleared_mask|=1u<<SEA_MAP;
	ldr	r3, [r0, #688]	@ _14, g_33(D)->productive_legs
@ src/game/rules.c:202:         if(g->productive_legs==SEA_SESSIONS) g->cleared_mask|=1u<<SEA_MAP;
	cmp	r3, #3	@ _14,
@ src/game/rules.c:202:         if(g->productive_legs==SEA_SESSIONS) g->cleared_mask|=1u<<SEA_MAP;
	ldreq	r3, [r0, #204]	@ _15, g_33(D)->cleared_mask
@ src/game/rules.c:202:         if(g->productive_legs==SEA_SESSIONS) g->cleared_mask|=1u<<SEA_MAP;
	orreq	r3, r3, #4096	@ _16, _15,
	streq	r3, [r0, #204]	@ _16, g_33(D)->cleared_mask
@ src/game/rules.c:203:         if(g->productive_legs==SEA_SESSIONS && !(g->badges&(1u<<16))) {
	ldr	r3, [r0, #688]	@ _17, g_33(D)->productive_legs
@ src/game/rules.c:203:         if(g->productive_legs==SEA_SESSIONS && !(g->badges&(1u<<16))) {
	cmp	r3, #3	@ _17,
	beq	.L316		@,
.L303:
@ src/game/rules.c:207:         g->trip_region=REGION_COUNT+1;
	mov	r2, #13	@ tmp169,
@ src/game/rules.c:208:         g->phase=RESULTS;
	mov	r3, #2	@ tmp170,
@ src/game/rules.c:207:         g->trip_region=REGION_COUNT+1;
	str	r2, [r0, #212]	@ tmp169, g_33(D)->trip_region
@ src/game/rules.c:208:         g->phase=RESULTS;
	str	r3, [r0, #4]	@ tmp170, g_33(D)->phase
	bx	lr	@
.L301:
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	mov	r2, #0	@ tmp171,
	str	r2, [r0, #440]	@ tmp171, g_33(D)->sea_clock
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	str	r2, [r0, #444]	@ tmp171, g_33(D)->sea_count
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	ldr	r1, [r0, #436]	@ _22, g_33(D)->sea_day
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	cmp	r1, #3	@ _22,
@ src/game/rules.c:213:         for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
	mov	r3, #2	@ tmp176,
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	movne	r1, #24	@ iftmp.45_24,
	moveq	r1, #180	@ iftmp.45_24,
@ src/game/rules.c:210:         g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
	str	r1, [r0, #452]	@ iftmp.45_24, g_33(D)->sea_spawn
@ src/game/rules.c:211:         g->sea_event=0;g->sea_event_clock=0;
	str	r2, [r0, #472]	@ tmp171, g_33(D)->sea_event
@ src/game/rules.c:211:         g->sea_event=0;g->sea_event_clock=0;
	str	r2, [r0, #476]	@ tmp171, g_33(D)->sea_event_clock
@ src/game/rules.c:212:         g->sea_mark_ticks=0;
	str	r2, [r0, #456]	@ tmp171, g_33(D)->sea_mark_ticks
@ src/game/rules.c:213:         for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
	str	r3, [r0, #500]	@ tmp176, g_33(D)->flock[0].state
	str	r3, [r0, #524]	@ tmp176, g_33(D)->flock[1].state
	str	r3, [r0, #548]	@ tmp176, g_33(D)->flock[2].state
	str	r3, [r0, #572]	@ tmp176, g_33(D)->flock[3].state
	str	r3, [r0, #596]	@ tmp176, g_33(D)->flock[4].state
	str	r3, [r0, #620]	@ tmp176, g_33(D)->flock[5].state
@ src/game/rules.c:215: }
	bx	lr	@
.L315:
@ src/game/rules.c:198:         g->sea_gift=1u;
	mov	r2, #1	@ tmp160,
	str	r2, [r0, #464]	@ tmp160, g_33(D)->sea_gift
@ src/game/rules.c:199:         g->gift_ping++; sound(g,FX_GIFT);
	ldr	r2, [r0, #636]	@ _11, g_33(D)->gift_ping
@ src/game/rules.c:199:         g->gift_ping++; sound(g,FX_GIFT);
	add	r2, r2, #1	@ _12, _11,
	str	r2, [r0, #636]	@ _12, g_33(D)->gift_ping
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _57, g_33(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _58, _57,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _59, _58,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #18	@ _60, _59,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _60, g_33(D)->sound_event
.L300:
	add	r2, r0, r3, lsl #2	@ _75, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _62, MEM <volatile uint32_t> [(volatile struct GameState *)_75 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _62,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L317		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L300		@,
	b	.L299		@
.L316:
@ src/game/rules.c:203:         if(g->productive_legs==SEA_SESSIONS && !(g->badges&(1u<<16))) {
	ldr	r3, [r0, #228]	@ _18, g_33(D)->badges
@ src/game/rules.c:203:         if(g->productive_legs==SEA_SESSIONS && !(g->badges&(1u<<16))) {
	ands	r3, r3, #65536	@ i, _18,
	bne	.L303		@,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	mov	ip, #16	@ tmp164,
@ src/game/rules.c:172:     g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
	mov	r1, #180	@ tmp165,
@ src/game/rules.c:204:             g->badges|=1u<<16;
	ldr	r2, [r0, #228]	@ _20, g_33(D)->badges
@ src/game/rules.c:204:             g->badges|=1u<<16;
	orr	r2, r2, #65536	@ _21, _20,
	str	r2, [r0, #228]	@ _21, g_33(D)->badges
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	str	ip, [r0, #272]	@ tmp164, g_33(D)->badge_banner_id
@ src/game/rules.c:172:     g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
	str	r1, [r0, #268]	@ tmp165, g_33(D)->badge_banner_ticks
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _71, g_33(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _72, _71,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _73, _72,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #11	@ _74, _73,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _74, g_33(D)->sound_event
.L306:
	add	r2, r0, r3, lsl #2	@ _110, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _76, MEM <volatile uint32_t> [(volatile struct GameState *)_110 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _76,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L318		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L306		@,
.L305:
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	ldr	r3, [r0, #632]	@ _69, g_33(D)->badge_ping
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	add	r3, r3, #1	@ _70, _69,
	str	r3, [r0, #632]	@ _70, g_33(D)->badge_ping
	b	.L303		@
.L317:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _63, g_33(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _63, MEM <volatile uint32_t> [(volatile struct GameState *)_75 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L299		@
.L318:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _77, g_33(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _77, MEM <volatile uint32_t> [(volatile struct GameState *)_110 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L305		@
	.size	sea_finish_session, .-sea_finish_session
	.align	2
	.global	region_species
	.syntax unified
	.arm
	.type	region_species, %function
region_species:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r3, .L320	@ tmp119,
	add	r0, r0, r0, lsl #3	@ tmp122, tmp127, tmp127,
	add	r3, r3, r0	@ tmp123, tmp119, tmp122
	add	r3, r3, r1	@ tmp124, tmp123, tmp128
@ src/game/species_data.h:65: }
	ldrb	r0, [r3, #1336]	@ zero_extendqisi2	@, visits[region_3(D)][slot_4(D)]
	bx	lr	@
.L321:
	.align	2
.L320:
	.word	.LANCHOR0
	.size	region_species, .-region_species
	.align	2
	.global	species_is_guest
	.syntax unified
	.arm
	.type	species_is_guest, %function
species_is_guest:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:67: int species_is_guest(unsigned id) { return id==0; }
	rsbs	r0, r0, #1	@, tmp120,
	movcc	r0, #0	@,
	bx	lr	@
	.size	species_is_guest, .-species_is_guest
	.align	2
	.global	species_rarity
	.syntax unified
	.arm
	.type	species_rarity, %function
species_rarity:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:75:     return ranks[id];
	ldr	r3, .L324	@ tmp118,
	add	r3, r3, r0	@ tmp119, tmp118, tmp120
@ src/game/species_data.h:76: }
	ldrb	r0, [r3, #1508]	@ zero_extendqisi2	@, ranks[id_3(D)]
	bx	lr	@
.L325:
	.align	2
.L324:
	.word	.LANCHOR0
	.size	species_rarity, .-species_rarity
	.align	2
	.global	species_status
	.syntax unified
	.arm
	.type	species_status, %function
species_status:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:84:     return status[id];
	ldr	r3, .L327	@ tmp118,
	add	r3, r3, r0	@ tmp119, tmp118, tmp120
@ src/game/species_data.h:85: }
	ldrb	r0, [r3, #1548]	@ zero_extendqisi2	@, status[id_3(D)]
	bx	lr	@
.L328:
	.align	2
.L327:
	.word	.LANCHOR0
	.size	species_status, .-species_status
	.align	2
	.global	species_rarity_text
	.syntax unified
	.arm
	.type	species_rarity_text, %function
species_rarity_text:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:88:     return text[species_status(id)];
	ldr	r3, .L330	@ tmp119,
@ src/game/species_data.h:84:     return status[id];
	add	r0, r3, r0	@ tmp121, tmp119, tmp126
	ldrb	r2, [r0, #1548]	@ zero_extendqisi2	@ _5, status[id_2(D)]
@ src/game/species_data.h:88:     return text[species_status(id)];
	add	r3, r3, r2, lsl #2	@ tmp123, tmp119, _5,
@ src/game/species_data.h:89: }
	ldr	r0, [r3, #1588]	@, text[_5]
	bx	lr	@
.L331:
	.align	2
.L330:
	.word	.LANCHOR0
	.size	species_rarity_text, .-species_rarity_text
	.align	2
	.global	species_galliform_mask
	.syntax unified
	.arm
	.type	species_galliform_mask, %function
species_galliform_mask:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/species_data.h:92: }
	mov	r0, #360710144	@,
	bx	lr	@
	.size	species_galliform_mask, .-species_galliform_mask
	.align	2
	.global	rules_count
	.syntax unified
	.arm
	.type	rules_count, %function
rules_count:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	subs	r3, r0, #0	@ bits, tmp119
	beq	.L336		@,
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r0, #0	@ <retval>,
.L335:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r2, r3, #1	@ _1, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r0, r0, r2	@ <retval>, <retval>, _1
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L335		@,
	bx	lr	@
.L336:
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r0, r3	@ <retval>, bits
@ src/game/rules.c:9: }
	bx	lr	@
	.size	rules_count, .-rules_count
	.align	2
	.global	rules_atlas_has
	.syntax unified
	.arm
	.type	rules_atlas_has, %function
rules_atlas_has:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:12:     if(species>=SPECIES_COUNT)return 0;
	cmp	r1, #38	@ species,
	bhi	.L342		@,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	mov	r2, #1	@ tmp127,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	cmp	r1, #31	@ species,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	ldrls	r3, [r0, #144]	@ _1, g_8(D)->atlas_seen
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ldrhi	r3, [r0, #680]	@ _13, g_8(D)->atlas_high
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	subhi	r1, r1, #32	@ _14, species,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ands	r3, r3, r2, lsl r1	@, tmp141, _13, tmp133,
	movne	r0, r2	@ <retval>,
	moveq	r0, #0	@ <retval>,
	bx	lr	@
.L342:
@ src/game/rules.c:12:     if(species>=SPECIES_COUNT)return 0;
	mov	r0, #0	@ <retval>,
@ src/game/rules.c:19: }
	bx	lr	@
	.size	rules_atlas_has, .-rules_atlas_has
	.align	2
	.global	rules_atlas_count
	.syntax unified
	.arm
	.type	rules_atlas_count, %function
rules_atlas_count:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	mov	r3, #0	@ id,
@ src/game/rules.c:20: unsigned rules_atlas_count(const volatile GameState *g) {
	mov	ip, r0	@ g, tmp141
	str	lr, [sp, #-4]!	@,
@ src/game/rules.c:21:     unsigned count=0;
	mov	r0, r3	@ <retval>, id
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	mov	lr, #1	@ tmp140,
	b	.L347		@
.L344:
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	ldr	r2, [ip, #680]	@ _18, g_7(D)->atlas_high
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	add	r3, r3, #1	@ id, id,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	and	r2, r2, lr, lsl r1	@ _22, _18, tmp140,
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r2, #0	@ _22,
	addne	r0, r0, #1	@,, <retval>, <retval>
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r3, #39	@ id,
	beq	.L349		@,
.L347:
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	cmp	r3, #31	@ id,
@ src/game/rules.c:18:     return (g->atlas_high&(1u<<(species-32)))!=0;
	sub	r1, r3, #32	@ _19, id,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	bhi	.L344		@,
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	ldr	r2, [ip, #144]	@ _17, g_7(D)->atlas_seen
@ src/game/rules.c:17:     if(species<32)return (g->atlas_seen&(1u<<species))!=0;
	and	r2, r2, lr, lsl r3	@ _5, _17, tmp140,
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	cmp	r2, #0	@ _5,
	addne	r0, r0, #1	@,, <retval>, <retval>
@ src/game/rules.c:22:     for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
	add	r3, r3, #1	@ id, id,
	b	.L347		@
.L349:
@ src/game/rules.c:24: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
	.size	rules_atlas_count, .-rules_atlas_count
	.align	2
	.global	rules_cost
	.syntax unified
	.arm
	.type	rules_cost, %function
rules_cost:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:27:     if(g->seen&(1u<<id)) return 0;
	mov	r1, #1	@ tmp145,
@ src/game/rules.c:26:     uint32_t id=g->habitat*3+g->selection;
	ldr	r2, [r0, #8]	@ _1, g_15(D)->habitat
@ src/game/rules.c:26:     uint32_t id=g->habitat*3+g->selection;
	ldr	ip, [r0, #12]	@ _3, g_15(D)->selection
@ src/game/rules.c:25: uint32_t rules_cost(const volatile GameState *g) {
	mov	r3, r0	@ g, tmp174
@ src/game/rules.c:26:     uint32_t id=g->habitat*3+g->selection;
	add	r2, r2, r2, lsl r1	@ _2, _1, _1,
@ src/game/rules.c:27:     if(g->seen&(1u<<id)) return 0;
	ldr	r0, [r0, #32]	@ _4, g_15(D)->seen
@ src/game/rules.c:26:     uint32_t id=g->habitat*3+g->selection;
	add	r2, r2, ip	@ id, _2, _3
@ src/game/rules.c:27:     if(g->seen&(1u<<id)) return 0;
	ands	r0, r0, r1, lsl r2	@, <retval>, _4, tmp145,
	bne	.L356		@,
@ src/game/rules.c:28:     unsigned cost=campaign_cost(g,birds[region_species(g->region,id)].cost);
	ldr	r1, [r3, #124]	@ _7, g_15(D)->region
@ src/game/campaign.h:30:     if (g->assist) return 0;
	ldr	ip, [r3, #240]	@ _17, g_15(D)->assist
@ src/game/campaign.h:30:     if (g->assist) return 0;
	cmp	ip, #0	@ _17,
@ src/game/rules.c:25: uint32_t rules_cost(const volatile GameState *g) {
	push	{r4, lr}	@
@ src/game/campaign.h:30:     if (g->assist) return 0;
	bne	.L352		@,
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	lr, [r3, #124]	@ _25, g_15(D)->region
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	ip, .L365	@ tmp163,
	umull	r4, ip, lr, ip	@ tmp175, tmp162, _25, tmp162
@ src/game/rules.c:28:     unsigned cost=campaign_cost(g,birds[region_species(g->region,id)].cost);
	ldr	r0, .L365+4	@ tmp146,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r1, r1, r1, lsl #3	@ tmp150, _7, _7,
	add	r1, r0, r1	@ tmp151, tmp146, tmp150
	add	r1, r1, r2	@ tmp152, tmp151, id
	ldrb	r2, [r1, #1336]	@ zero_extendqisi2	@ _22, visits[_7][id_16]
@ src/game/rules.c:28:     unsigned cost=campaign_cost(g,birds[region_species(g->region,id)].cost);
	add	r2, r2, r2, lsl #1	@ tmp158, _22, _22,
	add	r0, r0, r2, lsl #3	@ tmp160, tmp146, tmp158,
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	lsr	r2, ip, #1	@ district, tmp162,
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	ip, [r3, #52]	@ _27, g_15(D)->location
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	r1, [r3, #8]	@ _28, g_15(D)->habitat
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	cmp	ip, r1	@ _27, _28
@ src/game/rules.c:28:     unsigned cost=campaign_cost(g,birds[region_species(g->region,id)].cost);
	ldr	r0, [r0, #412]	@ <retval>, birds[_22].cost
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	beq	.L353		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r2, #1	@ district,
	beq	.L352		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	lr, #2	@ _25,
	bhi	.L354		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	ldr	r2, [r3, #244]	@ _29, g_15(D)->tide_pass
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r2, #0	@ _29,
	bne	.L352		@,
.L354:
@ src/game/campaign.h:34:         return base + 1;
	add	r0, r0, #1	@ <retval>, <retval>,
.L352:
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	ldr	r2, [r3, #76]	@ _9, g_15(D)->focus_stage
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	cmp	r2, #2	@ _9,
	beq	.L364		@,
.L350:
@ src/game/rules.c:30: }
	pop	{r4, lr}	@
	bx	lr	@
.L364:
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	ldr	r3, [r3, #240]	@ _10, g_15(D)->assist
@ src/game/rules.c:30: }
	pop	{r4, lr}	@
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	cmp	r3, #0	@ _10,
	addeq	r0, r0, #1	@,, <retval>, <retval>
@ src/game/rules.c:30: }
	bx	lr	@
.L356:
@ src/game/rules.c:27:     if(g->seen&(1u<<id)) return 0;
	mov	r0, #0	@ <retval>,
@ src/game/rules.c:30: }
	bx	lr	@
.L353:
@ src/game/campaign.h:36:     unsigned alert = g->alert;
	ldr	r1, [r3, #56]	@ alert, g_15(D)->alert
@ src/game/campaign.h:37:     if (district == 2 && alert) alert--;
	sub	ip, r2, #2	@, _38,
	rsbs	r2, ip, #0	@ _38,,
	adc	r2, r2, ip	@ _38, _38,
	cmp	r1, #0	@ alert,
	moveq	r2, #0	@ _38,
@ src/game/campaign.h:38:     return base + alert;
	sub	r2, r0, r2	@ _39, <retval>, _38
	add	r0, r2, r1	@ <retval>, _39, alert
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	ldr	r2, [r3, #76]	@ _9, g_15(D)->focus_stage
@ src/game/rules.c:29:     return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
	cmp	r2, #2	@ _9,
	bne	.L350		@,
	b	.L364		@
.L366:
	.align	2
.L365:
	.word	-1431655765
	.word	.LANCHOR0
	.size	rules_cost, .-rules_cost
	.align	2
	.global	rules_focus_start
	.syntax unified
	.arm
	.type	rules_focus_start, %function
rules_focus_start:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	r3, [r0, #8]	@ _1, g_15(D)->habitat
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	ip, [r0, #12]	@ _3, g_15(D)->selection
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	r2, [r0, #20]	@ _5, g_15(D)->day
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, r3, lsl #1	@ _2, _1, _1,
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, ip	@ id, _2, _3
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	ip, r2, r2, lsl #1	@ _6, _5, _5,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, [r0, #124]	@ _7, g_15(D)->region
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r1, .L372	@ tmp141,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp145, _7, _7,
	add	r2, r1, r2	@ tmp146, tmp141, tmp145
	add	r2, r2, r3	@ tmp147, tmp146, id
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _22, visits[_7][id_16]
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	add	r2, r2, r2, lsl #1	@ tmp153, _22, _22,
	add	r1, r1, r2, lsl #3	@ tmp155, tmp141, tmp153,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, [r1, #412]	@ birds[_22].cost, birds[_22].cost
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	rsb	r3, r3, r3, lsl #3	@ _4, id, id,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	cmp	r2, #1	@ birds[_22].cost,
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, ip	@ offset, _4, _6
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	beq	.L371		@,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	ldr	r2, [r0, #76]	@ _10, g_15(D)->focus_stage
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	cmp	r2, #0	@ _10,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	ldrne	r2, .L372+4	@ tmp172,
	umullne	r1, r2, r3, r2	@ tmp181, tmp171, offset, tmp171
	lsrne	r2, r2, #1	@ tmp170, tmp171,
	addne	r2, r2, r2, lsl #3	@ tmp175, tmp170, tmp170,
	subne	r2, r3, r2	@ _11, offset, tmp175
@ src/game/rules.c:35:     return 12+offset%8;
	andeq	r3, r3, #7	@ _12, offset,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	addne	r0, r2, #40	@ <retval>, _11,
@ src/game/rules.c:35:     return 12+offset%8;
	addeq	r0, r3, #12	@ <retval>, _12,
@ src/game/rules.c:36: }
	bx	lr	@
.L371:
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, .L372+8	@ tmp160,
	umull	r1, r2, r3, r2	@ tmp180, tmp159, offset, tmp159
	sub	r1, r3, r2	@ tmp161, offset, tmp159
	add	r2, r2, r1, lsr #1	@ tmp163, tmp159, tmp161,
	lsr	r2, r2, #4	@ tmp158, tmp163,
	add	r1, r2, r2, lsl #3	@ tmp166, tmp158, tmp158,
	add	r2, r2, r1, lsl #1	@ tmp168, tmp158, tmp166,
	sub	r2, r3, r2	@ _9, offset, tmp168
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	add	r0, r2, #18	@ <retval>, _9,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	bx	lr	@
.L373:
	.align	2
.L372:
	.word	.LANCHOR0
	.word	954437177
	.word	-1356305461
	.size	rules_focus_start, .-rules_focus_start
	.align	2
	.global	rules_focus_width
	.syntax unified
	.arm
	.type	rules_focus_width, %function
rules_focus_width:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	mov	r3, r0	@ g, tmp247
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	ldr	r2, [r0, #124]	@ _1, g_18(D)->region
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	ldr	r0, [r0, #8]	@ _2, g_18(D)->habitat
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	ldr	r1, .L391	@ tmp246,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r0, r0, r0, lsl #1	@ tmp165, _2, _2,
	add	r2, r2, r2, lsl #3	@ tmp162, _1, _1,
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	ldr	ip, [r3, #12]	@ _4, g_18(D)->selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r0	@ tmp166, tmp162, tmp165
	add	r2, r1, r2	@ tmp167, tmp246, tmp166
	add	r2, r2, ip	@ tmp168, tmp167, _4
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _21, visits[_1][_5]
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	ldr	r0, [r3, #76]	@ _6, g_18(D)->focus_stage
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	add	r2, r2, r2, lsl #1	@ tmp174, _21, _21,
	add	r2, r1, r2, lsl #3	@ tmp176, tmp246, tmp174,
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	cmp	r0, #0	@ _6,
@ src/game/rules.c:37: uint32_t rules_focus_width(const volatile GameState *g) {
	push	{r4, r5, r6, r7, lr}	@
@ src/game/rules.c:38:     uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
	ldr	r2, [r2, #412]	@ cost, birds[_21].cost
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	beq	.L375		@,
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	cmp	r2, #2	@ cost,
	moveq	r0, #8	@ width,
	movne	r0, #6	@ width,
.L376:
@ src/game/rules.c:40:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [r3, #124]	@ _7, g_18(D)->region
@ src/game/rules.c:40:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	ip, [r3, #8]	@ _8, g_18(D)->habitat
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp182, _7, _7,
	add	ip, ip, ip, lsl #1	@ tmp185, _8, _8,
	add	r2, r2, ip	@ tmp186, tmp182, tmp185
@ src/game/rules.c:40:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	ip, [r3, #12]	@ _10, g_18(D)->selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r1, r2	@ tmp187, tmp246, tmp186
	add	r2, r2, ip	@ tmp188, tmp187, _10
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _28, visits[_7][_11]
@ src/game/species_data.h:75:     return ranks[id];
	add	r2, r1, r2	@ tmp192, tmp246, _28
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	r5, [r3, #124]	@ _29, g_18(D)->region
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	ip, .L391+4	@ tmp198,
@ src/game/rules.c:41:     if(species_rarity(id)>=3) width--;
	ldrb	r2, [r2, #1508]	@ zero_extendqisi2	@ ranks[_28], ranks[_28]
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	umull	lr, r5, ip, r5	@ tmp248, tmp197, tmp198, tmp197
@ src/game/rules.c:41:     if(species_rarity(id)>=3) width--;
	cmp	r2, #2	@ ranks[_28],
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	r2, [r3, #124]	@ _31, g_18(D)->region
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	lr, [r3, #8]	@ _40, g_18(D)->habitat
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	r4, [r3, #12]	@ _42, g_18(D)->selection
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	umull	r6, r7, ip, r2	@ tmp249, tmp200, tmp198, _31
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	lr, lr, lr, lsl #1	@ _41, _40, _40,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	r4, lr, r4	@ _43, _41, _42
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	lr, [r3, #124]	@ _44, g_18(D)->region
	umull	r6, ip, lr, ip	@ tmp250, tmp210, _44, tmp210
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	bic	r6, r7, #1	@ tmp203, tmp200,
	add	r6, r6, r7, lsr #1	@ tmp204, tmp203, tmp200,
	sub	r2, r2, r6	@ _32, _31, tmp204
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	add	r2, r2, r5, lsr #1	@ _33, _32, tmp197,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	bic	r5, ip, #1	@ tmp213, tmp210,
	add	r5, r5, ip, lsr #1	@ tmp214, tmp213, tmp210,
	sub	lr, lr, r5	@ tmp215, _44, tmp214
@ src/game/rules.c:41:     if(species_rarity(id)>=3) width--;
	subhi	r0, r0, #1	@ width, width,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	lr, #2	@ tmp215,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r1, #9	@ iftmp.51_48,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	lsr	ip, ip, #1	@ tmp209, tmp210,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	addeq	r1, r1, ip	@ tmp233, tmp246, tmp209
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r1, [r1, #1608]	@ zero_extendqisi2	@ iftmp.51_48, subjects[_46]
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	cmp	r4, r1	@ _43, iftmp.51_48
	addeq	r2, r2, #1	@,, deduction, _33
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	add	r1, r2, #3	@ _37, deduction,
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	cmp	r0, r1	@ width, _37
	bls	.L389		@,
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	ldr	r3, [r3, #76]	@ _12, g_18(D)->focus_stage
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	sub	r0, r0, r2	@ <retval>, width, deduction
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	sub	r2, r3, #2	@, tmp243,
	rsbs	r3, r2, #0	@ tmp243,,
	adc	r3, r3, r2	@ tmp243, tmp243,
	cmp	r0, #3	@ <retval>,
	movls	r3, #0	@ tmp243,
	cmp	r3, #0	@ tmp243,
	bne	.L390		@,
@ src/game/rules.c:44: }
	pop	{r4, r5, r6, r7, lr}	@
	bx	lr	@
.L375:
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	cmp	r2, #1	@ cost,
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	moveq	r0, #18	@ width,
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	beq	.L376		@,
@ src/game/rules.c:39:     unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
	cmp	r2, #2	@ cost,
	moveq	r0, #12	@ width,
	movne	r0, #8	@ width,
	b	.L376		@
.L389:
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	mov	r0, #3	@ <retval>,
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	ldr	r3, [r3, #76]	@ _52, g_18(D)->focus_stage
@ src/game/rules.c:44: }
	pop	{r4, r5, r6, r7, lr}	@
	bx	lr	@
.L390:
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	cmp	r0, #5	@ <retval>,
	movcc	r0, #5	@ _13,
@ src/game/rules.c:44: }
	pop	{r4, r5, r6, r7, lr}	@
@ src/game/rules.c:43:     return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
	sub	r0, r0, #2	@ <retval>, _13,
@ src/game/rules.c:44: }
	bx	lr	@
.L392:
	.align	2
.L391:
	.word	.LANCHOR0
	.word	-1431655765
	.size	rules_focus_width, .-rules_focus_width
	.align	2
	.global	rules_subject
	.syntax unified
	.arm
	.type	rules_subject, %function
rules_subject:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	ldr	r2, [r0, #124]	@ _1, g_15(D)->region
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	cmp	r2, #12	@ _1,
@ src/game/rules.c:45: uint32_t rules_subject(const volatile GameState *g) {
	mov	r3, r0	@ g, tmp177
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	beq	.L402		@,
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	ldr	r2, [r0, #124]	@ _5, g_15(D)->region
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	cmp	r2, #9	@ _5,
	beq	.L396		@,
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	ldr	r2, [r0, #124]	@ _6, g_15(D)->region
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	cmp	r2, #10	@ _6,
	beq	.L396		@,
@ src/game/rules.c:51:     unsigned slot=subjects[g->day-1];
	ldr	r1, .L403	@ tmp148,
@ src/game/rules.c:51:     unsigned slot=subjects[g->day-1];
	ldr	r0, [r0, #20]	@ _20, g_15(D)->day
@ src/game/rules.c:52:     const Bird *target=&birds[region_species(g->region,slot)];
	ldr	r2, [r3, #124]	@ _24, g_15(D)->region
@ src/game/rules.c:51:     unsigned slot=subjects[g->day-1];
	add	r0, r1, r0	@ tmp149, tmp148, _20
@ src/game/rules.c:51:     unsigned slot=subjects[g->day-1];
	ldrb	r0, [r0, #1623]	@ zero_extendqisi2	@ <retval>, subjects[_21]
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp153, _24, _24,
	add	r2, r1, r2	@ tmp154, tmp148, tmp153
	add	r2, r2, r0	@ tmp155, tmp154, <retval>
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _26, visits[_24][slot_23]
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	add	r2, r2, r2, lsl #1	@ tmp176, _26, _26,
	add	r1, r1, r2, lsl #3	@ tmp163, tmp148, tmp176,
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	ldr	r2, [r1, #412]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].cost, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].cost
	cmp	r2, #3	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].cost,
	bxne	lr	@
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	ldr	r3, [r3, #20]	@ _29, g_15(D)->day
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	ldr	r2, [r1, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].preferred
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	sub	r3, r3, #1	@ _30, _29,
@ src/game/rules.c:54:     if(target->cost==3 && target->preferred!=g->day-1)return 5;
	cmp	r2, r3	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_26].preferred, _30
	movne	r0, #5	@ <retval>,
@ src/game/rules.c:56: }
	bx	lr	@
.L396:
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	ldr	r2, [r3, #124]	@ _7, g_15(D)->region
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	ldr	r1, .L403	@ tmp139,
	sub	r2, r2, #9	@ tmp140, _7,
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	ldr	r0, [r3, #20]	@ _9, g_15(D)->day
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	add	r2, r2, r2, lsl #1	@ tmp143, tmp140, tmp140,
	add	r3, r1, r2	@ tmp144, tmp139, tmp143
	add	r3, r3, r0	@ tmp145, tmp144, _9
	ldrb	r0, [r3, #1615]	@ zero_extendqisi2	@ <retval>, northern[_8][_10]
@ src/game/rules.c:50:     if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
	bx	lr	@
.L402:
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	ldr	r2, [r0, #20]	@ _2, g_15(D)->day
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	ldr	r3, .L403	@ tmp137,
	add	r3, r3, r2	@ tmp138, tmp137, _2
	ldrb	r0, [r3, #1611]	@ zero_extendqisi2	@ <retval>, sea_subjects[_3]
@ src/game/rules.c:48:     if(g->region==SEA_MAP)return sea_subjects[g->day-1];
	bx	lr	@
.L404:
	.align	2
.L403:
	.word	.LANCHOR0
	.size	rules_subject, .-rules_subject
	.align	2
	.global	rules_gold_start
	.syntax unified
	.arm
	.type	rules_gold_start, %function
rules_gold_start:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	r3, [r0, #8]	@ _10, g_6(D)->habitat
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	ip, [r0, #12]	@ _12, g_6(D)->selection
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	ldr	r2, [r0, #20]	@ _15, g_6(D)->day
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, r3, lsl #1	@ _11, _10, _10,
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, ip	@ id, _11, _12
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	ip, r2, r2, lsl #1	@ _16, _15, _15,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, [r0, #124]	@ _18, g_6(D)->region
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r1, .L411	@ tmp145,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp149, _18, _18,
	add	r2, r1, r2	@ tmp150, tmp145, tmp149
	add	r2, r2, r3	@ tmp151, tmp150, id
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _20, visits[_18][id_13]
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	add	r2, r2, r2, lsl #1	@ tmp157, _20, _20,
	add	r1, r1, r2, lsl #3	@ tmp159, tmp145, tmp157,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, [r1, #412]	@ birds[_20].cost, birds[_20].cost
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	rsb	r3, r3, r3, lsl #3	@ _14, id, id,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	cmp	r2, #1	@ birds[_20].cost,
@ src/game/rules.c:57: uint32_t rules_gold_start(const volatile GameState *g) {
	push	{r4, lr}	@
@ src/game/rules.c:32:     unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
	add	r3, r3, ip	@ offset, _14, _16
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	beq	.L410		@,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	ldr	r2, [r0, #76]	@ _24, g_6(D)->focus_stage
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	cmp	r2, #0	@ _24,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	ldrne	r2, .L411+4	@ tmp176,
	umullne	r1, r2, r3, r2	@ tmp188, tmp175, offset, tmp175
	lsrne	r2, r2, #1	@ tmp174, tmp175,
	addne	r2, r2, r2, lsl #3	@ tmp179, tmp174, tmp174,
	subne	r2, r3, r2	@ _25, offset, tmp179
@ src/game/rules.c:35:     return 12+offset%8;
	andeq	r3, r3, #7	@ _27, offset,
@ src/game/rules.c:34:     if(g->focus_stage) return 40+offset%9;
	addne	r4, r2, #40	@ _28, _25,
@ src/game/rules.c:35:     return 12+offset%8;
	addeq	r4, r3, #12	@ _28, _27,
.L407:
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	bl	rules_focus_width		@
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	sub	r0, r0, #2	@ _3, tmp186,
@ src/game/rules.c:59: }
	add	r0, r4, r0, lsr #1	@, _28, _3,
	pop	{r4, lr}	@
	bx	lr	@
.L410:
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	ldr	r2, .L411+8	@ tmp164,
	umull	r1, r2, r3, r2	@ tmp187, tmp163, offset, tmp163
	sub	r1, r3, r2	@ tmp165, offset, tmp163
	add	r2, r2, r1, lsr #1	@ tmp167, tmp163, tmp165,
	lsr	r2, r2, #4	@ tmp162, tmp167,
	add	r1, r2, r2, lsl #3	@ tmp170, tmp162, tmp162,
	add	r2, r2, r1, lsl #1	@ tmp172, tmp162, tmp170,
	sub	r2, r3, r2	@ _22, offset, tmp172
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	add	r4, r2, #18	@ _28, _22,
@ src/game/rules.c:33:     if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
	b	.L407		@
.L412:
	.align	2
.L411:
	.word	.LANCHOR0
	.word	954437177
	.word	-1356305461
	.size	rules_gold_start, .-rules_gold_start
	.align	2
	.global	rules_framed
	.syntax unified
	.arm
	.type	rules_framed, %function
rules_framed:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [r0, #100]	@ _1, g_11(D)->bird_x
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r1, [r0, #108]	@ _2, g_11(D)->camera_x
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r1	@ dx_12, _1, _2
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	add	r3, r3, #14	@ _6, dx_12,
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	cmp	r3, #28	@ _6,
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [r0, #104]	@ _3, g_11(D)->bird_y
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [r0, #112]	@ _4, g_11(D)->camera_y
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	bhi	.L415		@,
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r0, r2, r3	@ dy_13, _3, _4
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	add	r0, r0, #10	@ _8, dy_13,
	cmp	r0, #20	@ _8,
	movhi	r0, #0	@ <retval>,
	movls	r0, #1	@ <retval>,
	bx	lr	@
.L415:
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	mov	r0, #0	@ <retval>,
@ src/game/rules.c:85: }
	bx	lr	@
	.size	rules_framed, .-rules_framed
	.align	2
	.global	rules_focus_blur
	.syntax unified
	.arm
	.type	rules_focus_blur, %function
rules_focus_blur:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:94:     if(g->phase==FRAMING) {
	ldr	r3, [r0, #4]	@ _1, g_20(D)->phase
@ src/game/rules.c:94:     if(g->phase==FRAMING) {
	cmp	r3, #6	@ _1,
@ src/game/rules.c:93: uint32_t rules_focus_blur(const volatile GameState *g) {
	push	{r4, r5, r6, lr}	@
@ src/game/rules.c:93: uint32_t rules_focus_blur(const volatile GameState *g) {
	mov	r4, r0	@ g, tmp148
@ src/game/rules.c:94:     if(g->phase==FRAMING) {
	beq	.L431		@,
@ src/game/rules.c:102:     uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
	bl	rules_focus_start		@
	mov	r5, r0	@ tmp149,
@ src/game/rules.c:102:     uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
	mov	r0, r4	@, g
	bl	rules_focus_width		@
@ src/game/rules.c:102:     uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
	ldr	r3, [r4, #64]	@ pos, g_20(D)->focus_pos
@ src/game/rules.c:103:     uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
	cmp	r5, r3	@ lo, pos
@ src/game/rules.c:103:     uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
	subhi	r0, r5, r3	@ <retval>, lo, pos
@ src/game/rules.c:103:     uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
	bls	.L432		@,
.L421:
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	cmp	r0, #1	@ <retval>,
	beq	.L416		@,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	cmp	r0, #3	@ <retval>,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	movls	r0, #2	@ <retval>,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	bls	.L416		@,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	cmp	r0, #6	@ <retval>,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	movls	r0, #3	@ <retval>,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	bls	.L416		@,
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	cmp	r0, #10	@ <retval>,
	movhi	r0, #5	@ <retval>,
	movls	r0, #4	@ <retval>,
@ src/game/rules.c:105: }
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L432:
@ src/game/rules.c:102:     uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
	add	r0, r0, r5	@ _10, _9, lo
@ src/game/rules.c:102:     uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
	sub	r0, r0, #1	@ hi, _10,
@ src/game/rules.c:103:     uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
	cmp	r0, r3	@ hi, pos
	bcc	.L433		@,
.L423:
@ src/game/rules.c:104:     return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
	mov	r0, #0	@ <retval>,
.L416:
@ src/game/rules.c:105: }
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L431:
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [r0, #100]	@ _2, g_20(D)->bird_x
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r0, [r0, #108]	@ _3, g_20(D)->camera_x
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [r4, #104]	@ _4, g_20(D)->bird_y
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r1, [r4, #112]	@ _5, g_20(D)->camera_y
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r1	@ dy_29, _4, _5
@ src/game/rules.c:95:         int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r2, r2, r0	@ dx_28, _2, _3
@ src/game/rules.c:97:         if(dy<0) dy=-dy;
	cmp	r3, #0	@ _15,
	rsblt	r3, r3, #0	@ _15, dy_29,
@ src/game/rules.c:96:         if(dx<0) dx=-dx;
	cmp	r2, #0	@ _14,
	rsblt	r2, r2, #0	@ _14, dx_28,
@ src/game/rules.c:99:         if(dy-FRAME_HALF_H>outside) outside=dy-FRAME_HALF_H;
	sub	r3, r3, #10	@ _6, _15,
@ src/game/rules.c:98:         int outside=dx-FRAME_HALF_W;
	sub	r2, r2, #14	@ outside_30, _14,
@ src/game/rules.c:99:         if(dy-FRAME_HALF_H>outside) outside=dy-FRAME_HALF_H;
	cmp	r3, r2	@ _6, outside_30
	movlt	r3, r2	@ _16, outside_30
@ src/game/rules.c:100:         return outside<=0?0:(unsigned)bounded(1+outside/6,1,4);
	cmp	r3, #0	@ _16,
	ble	.L423		@,
@ src/game/rules.c:100:         return outside<=0?0:(unsigned)bounded(1+outside/6,1,4);
	ldr	r0, .L434	@ tmp144,
	smull	r2, r0, r3, r0	@ tmp151, tmp143, _16, tmp143
	sub	r0, r0, r3, asr #31	@ _7, tmp143, _16,
@ src/game/rules.c:100:         return outside<=0?0:(unsigned)bounded(1+outside/6,1,4);
	add	r0, r0, #1	@ iftmp.17_31, _7,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r0, #4	@ iftmp.17_31,
	movge	r0, #4	@ iftmp.17_31,
@ src/game/rules.c:105: }
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L433:
@ src/game/rules.c:103:     uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
	sub	r0, r3, r0	@ <retval>, pos, hi
	b	.L421		@
.L435:
	.align	2
.L434:
	.word	715827883
	.size	rules_focus_blur, .-rules_focus_blur
	.align	2
	.global	campaign_badge_hidden
	.syntax unified
	.arm
	.type	campaign_badge_hidden, %function
campaign_badge_hidden:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	sub	r3, r1, #13	@ _1, id,
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	cmp	r3, #2	@ _1,
	bhi	.L438		@,
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	mov	r2, #1	@ tmp124,
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	ldr	r3, [r0, #228]	@ _2, g_8(D)->badges
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	ands	r3, r3, r2, lsl r1	@, tmp131, _2, tmp124,
	moveq	r0, r2	@ <retval>,
	movne	r0, #0	@ <retval>,
	bx	lr	@
.L438:
@ src/game/rules.c:160:     return id>=13 && id<=15 && !(g->badges&(1u<<id));
	mov	r0, #0	@ <retval>,
@ src/game/rules.c:161: }
	bx	lr	@
	.size	campaign_badge_hidden, .-campaign_badge_hidden
	.align	2
	.global	field_team
	.syntax unified
	.arm
	.type	field_team, %function
field_team:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	push	{r4, lr}	@
@ src/game/expedition.h:15:     unsigned crew=g->crew&LAND_MASK, team=g->squad&crew;
	ldr	lr, [r0, #420]	@ _1, g_10(D)->crew
@ src/game/expedition.h:15:     unsigned crew=g->crew&LAND_MASK, team=g->squad&crew;
	ldr	r0, [r0, #696]	@ _2, g_10(D)->squad
@ src/game/expedition.h:15:     unsigned crew=g->crew&LAND_MASK, team=g->squad&crew;
	lsl	lr, lr, #20	@ crew, _1,
	lsr	lr, lr, #20	@ crew, crew,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	ands	r0, r0, lr	@ <retval>, _2, crew
	mov	ip, r0	@ i, <retval>
	beq	.L440		@,
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r3, #0	@ n,
.L441:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r2, ip, #1	@ _13, i,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	ip, ip, #1	@ i, i,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r3, r3, r2	@ n, n, _13
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L441		@,
@ src/game/expedition.h:16:     if(rules_count(team)==SEA_CREW)return team;
	cmp	r3, #4	@ n,
	beq	.L439		@,
.L440:
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	mov	r3, #1	@ tmp134,
.L444:
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	and	r0, lr, r3, lsl ip	@ <retval>, crew, tmp134,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	add	ip, ip, #1	@ i, i,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	cmp	ip, #12	@ i,
	beq	.L439		@,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	cmp	r0, #0	@ <retval>,
	beq	.L444		@,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	mov	r4, #1	@ tmp137,
.L443:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	mov	r3, r0	@ bits, <retval>
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r2, #0	@ n,
.L445:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r1, r3, #1	@ _21, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r2, r2, r1	@ n, n, _21
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L445		@,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	cmp	r2, #3	@ n,
	bhi	.L439		@,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	and	r3, lr, r4, lsl ip	@ _27, crew, tmp137,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	add	ip, ip, #1	@ i, i,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	cmp	ip, #12	@ i,
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	orr	r0, r0, r3	@ <retval>, <retval>, _27
@ src/game/expedition.h:18:     for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
	bne	.L443		@,
.L439:
@ src/game/expedition.h:20: }
	pop	{r4, lr}	@
	bx	lr	@
	.size	field_team, .-field_team
	.align	2
	.global	deck_ready
	.syntax unified
	.arm
	.type	deck_ready, %function
deck_ready:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	ldr	r2, [r0, #624]	@ _1, g_12(D)->sea_pan
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	ldr	r1, [r0, #1432]	@ _2, g_12(D)->deck_origin
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	r3, [r0, #700]	@ _3, g_12(D)->deck_target
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	cmp	r3, #0	@ _3,
	beq	.L466		@,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	ip, [r0, #704]	@ _4, g_12(D)->deck_hold
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	ldr	r3, [r0, #696]	@ _5, g_12(D)->squad
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	tst	r3, #8	@ _5,
	moveq	r3, #24	@ iftmp.20_10,
	movne	r3, #18	@ iftmp.20_10,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	cmp	ip, r3	@ _4, iftmp.20_10
	bcc	.L466		@,
@ src/game/expedition.h:62:     int dx=g->sea_pan-g->deck_origin;
	sub	r2, r2, r1	@ dx_13, _1, _2
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	add	r2, r2, #5	@ _8, dx_13,
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	cmp	r2, #10	@ _8,
	movls	r0, #0	@ <retval>,
	movhi	r0, #1	@ <retval>,
	bx	lr	@
.L466:
@ src/game/expedition.h:63:     return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) && (dx>=6 || dx<=-6);
	mov	r0, #0	@ <retval>,
@ src/game/expedition.h:64: }
	bx	lr	@
	.size	deck_ready, .-deck_ready
	.align	2
	.global	guide_lead
	.syntax unified
	.arm
	.type	guide_lead, %function
guide_lead:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	mov	ip, r0	@ g, tmp157
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	ldr	r2, [ip, #212]	@ _1, g_7(D)->trip_region
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	ldr	r3, [ip, #124]	@ _2, g_7(D)->region
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	cmp	r2, r3	@ _1, _2
@ src/game/expedition.h:104: unsigned guide_lead(const volatile GameState *g,unsigned target) {
	mov	r0, r1	@ target, tmp158
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	bxne	lr	@
@ src/game/expedition.h:104: unsigned guide_lead(const volatile GameState *g,unsigned target) {
	push	{r4, r5, r6, lr}	@
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mov	r4, #1	@ tmp135,
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	ldr	lr, .L477	@ tmp130,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r1, .L477+4	@ tmp155,
	add	r5, r0, #9	@ _3, target,
.L470:
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	umull	r2, r3, lr, r0	@ tmp159, tmp129, tmp130, target
@ src/game/expedition.h:108:         const Bird *b=&birds[region_species(g->region,s)];
	ldr	r2, [ip, #124]	@ _14, g_7(D)->region
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	lsr	r3, r3, #1	@ s, tmp129,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r6, [ip, #32]	@ _17, g_7(D)->seen
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	add	r3, r3, r3, lsl #3	@ tmp133, s, s,
	sub	r3, r0, r3	@ s, target, tmp133
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp141, _14, _14,
	add	r2, r1, r2	@ tmp142, tmp155, tmp141
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ands	r6, r6, r4, lsl r3	@, tmp160, _17, tmp135,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r3	@ tmp143, tmp142, s
@ src/game/expedition.h:106:     for(unsigned n=0;n<9;n++) {
	add	r0, r0, #1	@ target, target,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	bne	.L469		@,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _16, visits[_14][s_13]
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	add	r2, r2, r2, lsl #1	@ tmp149, _16, _16,
	add	r2, r1, r2, lsl #3	@ tmp151, tmp155, tmp149,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r6, [ip, #24]	@ _21, g_7(D)->time
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r2, [r2, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred
	cmp	r2, r6	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_16].preferred, _21
	bcs	.L471		@,
.L469:
@ src/game/expedition.h:106:     for(unsigned n=0;n<9;n++) {
	cmp	r5, r0	@ _3, target
	bne	.L470		@,
@ src/game/expedition.h:111:     return 9;
	mov	r0, #9	@ target,
.L468:
@ src/game/expedition.h:112: }
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L471:
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mov	r0, r3	@ target, s
	b	.L468		@
.L478:
	.align	2
.L477:
	.word	954437177
	.word	.LANCHOR0
	.size	guide_lead, .-guide_lead
	.align	2
	.global	plan_options
	.syntax unified
	.arm
	.type	plan_options, %function
plan_options:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r2, [r0, #124]	@ _1, g_9(D)->region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r2, #11	@ _1,
	bhi	.L479		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r1, [r0, #124]	@ _2, g_9(D)->region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r2, [r0, #212]	@ _3, g_9(D)->trip_region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r1, r2	@ _2, _3
	beq	.L484		@,
.L479:
@ src/game/expedition.h:186: }
	mov	r0, #0	@,
	bx	lr	@
.L484:
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [r0, #208]	@ _4, g_9(D)->journal_return
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #1	@ _4,
	bne	.L479		@,
	b	plan_options.part.0		@
	.size	plan_options, .-plan_options
	.align	2
	.global	rules_tick
	.syntax unified
	.arm
	.type	rules_tick, %function
rules_tick:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:218:     if(g->phase==RESTART_CONFIRM)return 0;
	ldr	r3, [r0, #4]	@ _1, g_232(D)->phase
@ src/game/rules.c:218:     if(g->phase==RESTART_CONFIRM)return 0;
	cmp	r3, #22	@ _1,
	beq	.L716		@,
@ src/game/rules.c:219:     g->game_ticks++;
	ldr	r3, [r0, #424]	@ _2, g_232(D)->game_ticks
@ src/game/rules.c:219:     g->game_ticks++;
	add	r3, r3, #1	@ _3, _2,
	str	r3, [r0, #424]	@ _3, g_232(D)->game_ticks
@ src/game/rules.c:220:     unsigned old_banner=g->badge_banner_ticks,old_flock=g->flock_ticks;
	ldr	r2, [r0, #268]	@ old_banner, g_232(D)->badge_banner_ticks
@ src/game/rules.c:220:     unsigned old_banner=g->badge_banner_ticks,old_flock=g->flock_ticks;
	ldr	ip, [r0, #280]	@ old_flock, g_232(D)->flock_ticks
@ src/game/rules.c:221:     if(g->phase==PAUSE) {
	ldr	r3, [r0, #4]	@ _4, g_232(D)->phase
@ src/game/rules.c:221:     if(g->phase==PAUSE) {
	cmp	r3, #13	@ _4,
	beq	.L723		@,
@ src/game/rules.c:231:     if(g->phase!=WARDROBE && g->phase!=GIFTS) {
	ldr	r3, [r0, #4]	@ _12, g_232(D)->phase
@ src/game/rules.c:231:     if(g->phase!=WARDROBE && g->phase!=GIFTS) {
	cmp	r3, #11	@ _12,
@ src/game/rules.c:217: int rules_tick(volatile GameState *g,unsigned held) {
	push	{r4, r5, r6, r7, r8, lr}	@
@ src/game/rules.c:231:     if(g->phase!=WARDROBE && g->phase!=GIFTS) {
	beq	.L497		@,
@ src/game/rules.c:231:     if(g->phase!=WARDROBE && g->phase!=GIFTS) {
	ldr	r3, [r0, #4]	@ _13, g_232(D)->phase
@ src/game/rules.c:231:     if(g->phase!=WARDROBE && g->phase!=GIFTS) {
	cmp	r3, #19	@ _13,
	beq	.L497		@,
@ src/game/rules.c:232:         if (g->badge_banner_ticks) g->badge_banner_ticks--;
	ldr	r3, [r0, #268]	@ _14, g_232(D)->badge_banner_ticks
@ src/game/rules.c:232:         if (g->badge_banner_ticks) g->badge_banner_ticks--;
	cmp	r3, #0	@ _14,
@ src/game/rules.c:232:         if (g->badge_banner_ticks) g->badge_banner_ticks--;
	ldrne	r3, [r0, #268]	@ _15, g_232(D)->badge_banner_ticks
@ src/game/rules.c:232:         if (g->badge_banner_ticks) g->badge_banner_ticks--;
	subne	r3, r3, #1	@ _16, _15,
	strne	r3, [r0, #268]	@ _16, g_232(D)->badge_banner_ticks
@ src/game/rules.c:233:         if (g->sad_ticks) g->sad_ticks--;
	ldr	r3, [r0, #276]	@ _17, g_232(D)->sad_ticks
@ src/game/rules.c:233:         if (g->sad_ticks) g->sad_ticks--;
	cmp	r3, #0	@ _17,
@ src/game/rules.c:233:         if (g->sad_ticks) g->sad_ticks--;
	ldrne	r3, [r0, #276]	@ _18, g_232(D)->sad_ticks
@ src/game/rules.c:233:         if (g->sad_ticks) g->sad_ticks--;
	subne	r3, r3, #1	@ _19, _18,
	strne	r3, [r0, #276]	@ _19, g_232(D)->sad_ticks
@ src/game/rules.c:234:         if (g->flock_ticks) g->flock_ticks--;
	ldr	r3, [r0, #280]	@ _20, g_232(D)->flock_ticks
@ src/game/rules.c:234:         if (g->flock_ticks) g->flock_ticks--;
	cmp	r3, #0	@ _20,
@ src/game/rules.c:234:         if (g->flock_ticks) g->flock_ticks--;
	ldrne	r3, [r0, #280]	@ _21, g_232(D)->flock_ticks
@ src/game/rules.c:234:         if (g->flock_ticks) g->flock_ticks--;
	subne	r3, r3, #1	@ _22, _21,
	strne	r3, [r0, #280]	@ _22, g_232(D)->flock_ticks
.L497:
@ src/game/rules.c:236:     if(g->phase==SEAWATCH) {
	ldr	r3, [r0, #4]	@ _23, g_232(D)->phase
@ src/game/rules.c:236:     if(g->phase==SEAWATCH) {
	cmp	r3, #15	@ _23,
	beq	.L724		@,
@ src/game/rules.c:273:     if(g->phase==REWARD_ANIM) return reward_tick(g);
	ldr	r3, [r0, #4]	@ _90, g_232(D)->phase
@ src/game/rules.c:273:     if(g->phase==REWARD_ANIM) return reward_tick(g);
	cmp	r3, #18	@ _90,
	beq	.L725		@,
@ src/game/rules.c:274:     if(g->phase==FINALE) {
	ldr	r3, [r0, #4]	@ _91, g_232(D)->phase
@ src/game/rules.c:274:     if(g->phase==FINALE) {
	cmp	r3, #20	@ _91,
	beq	.L726		@,
@ src/game/rules.c:282:     if(g->phase==PAN) {
	ldr	r3, [r0, #4]	@ _99, g_232(D)->phase
@ src/game/rules.c:282:     if(g->phase==PAN) {
	cmp	r3, #16	@ _99,
	beq	.L727		@,
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	ldr	r3, [r0, #4]	@ _139, g_232(D)->phase
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	cmp	r3, #0	@ _139,
	beq	.L728		@,
@ src/game/rules.c:302:     if(g->phase==ABOUT || g->phase==GIFTS) return 0;
	ldr	r3, [r0, #4]	@ _144, g_232(D)->phase
@ src/game/rules.c:302:     if(g->phase==ABOUT || g->phase==GIFTS) return 0;
	cmp	r3, #17	@ _144,
	beq	.L489		@,
@ src/game/rules.c:302:     if(g->phase==ABOUT || g->phase==GIFTS) return 0;
	ldr	r3, [r0, #4]	@ _145, g_232(D)->phase
@ src/game/rules.c:302:     if(g->phase==ABOUT || g->phase==GIFTS) return 0;
	cmp	r3, #19	@ _145,
	beq	.L489		@,
@ src/game/rules.c:303:     if(g->phase==OVERWORLD) {
	ldr	r3, [r0, #4]	@ _146, g_232(D)->phase
@ src/game/rules.c:303:     if(g->phase==OVERWORLD) {
	cmp	r3, #7	@ _146,
	beq	.L729		@,
@ src/game/rules.c:308:     if(g->phase==PLAY) {
	ldr	r3, [r0, #4]	@ _148, g_232(D)->phase
@ src/game/rules.c:308:     if(g->phase==PLAY) {
	cmp	r3, #1	@ _148,
	beq	.L730		@,
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	ldr	r3, [r0, #92]	@ _159, g_232(D)->airborne
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	cmp	r3, #0	@ _159,
	beq	.L589		@,
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	ldr	r3, [r0, #4]	@ _160, g_232(D)->phase
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	cmp	r3, #6	@ _160,
	beq	.L588		@,
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	ldr	r3, [r0, #4]	@ _161, g_232(D)->phase
@ src/game/rules.c:313:     if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
	cmp	r3, #4	@ _161,
	beq	.L588		@,
.L589:
@ src/game/rules.c:321:     if(g->phase==HAPPY) {
	ldr	r3, [r0, #4]	@ _168, g_232(D)->phase
@ src/game/rules.c:321:     if(g->phase==HAPPY) {
	cmp	r3, #5	@ _168,
	beq	.L731		@,
@ src/game/rules.c:326:     if(g->phase!=FOCUS) return 0;
	ldr	r3, [r0, #4]	@ _176, g_232(D)->phase
@ src/game/rules.c:326:     if(g->phase!=FOCUS) return 0;
	cmp	r3, #4	@ _176,
	bne	.L489		@,
@ src/game/rules.c:327:     g->focus_ticks++;
	ldr	r3, [r0, #60]	@ _177, g_232(D)->focus_ticks
@ src/game/rules.c:327:     g->focus_ticks++;
	add	r3, r3, #1	@ _178, _177,
	str	r3, [r0, #60]	@ _178, g_232(D)->focus_ticks
@ src/game/rules.c:328:     if(g->focus_ticks&(FOCUS_PERIOD-1)) return 0;
	ldr	r3, [r0, #60]	@ _179, g_232(D)->focus_ticks
@ src/game/rules.c:328:     if(g->focus_ticks&(FOCUS_PERIOD-1)) return 0;
	tst	r3, #3	@ _179,
	bne	.L489		@,
@ src/game/rules.c:329:     if(g->focus_pos==FOCUS_MAX) g->focus_dir=1;
	ldr	r3, [r0, #64]	@ _181, g_232(D)->focus_pos
@ src/game/rules.c:329:     if(g->focus_pos==FOCUS_MAX) g->focus_dir=1;
	cmp	r3, #60	@ _181,
@ src/game/rules.c:329:     if(g->focus_pos==FOCUS_MAX) g->focus_dir=1;
	moveq	r3, #1	@ tmp861,
	streq	r3, [r0, #68]	@ tmp861,
@ src/game/rules.c:329:     if(g->focus_pos==FOCUS_MAX) g->focus_dir=1;
	beq	.L601		@,
@ src/game/rules.c:330:     else if(g->focus_pos==0) g->focus_dir=0;
	ldr	r3, [r0, #64]	@ _182, g_232(D)->focus_pos
@ src/game/rules.c:330:     else if(g->focus_pos==0) g->focus_dir=0;
	cmp	r3, #0	@ _182,
@ src/game/rules.c:330:     else if(g->focus_pos==0) g->focus_dir=0;
	streq	r3, [r0, #68]	@ _182,
.L601:
@ src/game/rules.c:331:     if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
	ldr	r3, [r0, #68]	@ _183, g_232(D)->focus_dir
@ src/game/rules.c:331:     if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
	cmp	r3, #0	@ _183,
@ src/game/rules.c:331:     if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
	ldr	r3, [r0, #64]	@ _184,
@ src/game/rules.c:331:     if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
	subne	r3, r3, #1	@ _185, _184,
@ src/game/rules.c:331:     if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
	addeq	r3, r3, #1	@ _187, _186,
	str	r3, [r0, #64]	@ _187,
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	ldr	r3, [r0, #76]	@ _188, g_232(D)->focus_stage
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	cmp	r3, #0	@ _188,
	beq	.L491		@,
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	ldr	r3, [r0, #80]	@ _189, g_232(D)->follow_left
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	cmp	r3, #0	@ _189,
	beq	.L491		@,
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	ldr	r3, [r0, #80]	@ _190, g_232(D)->follow_left
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	sub	r3, r3, #1	@ _191, _190,
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	cmp	r3, #0	@ _191,
	str	r3, [r0, #80]	@ _191, g_232(D)->follow_left
	bne	.L491		@,
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	mov	r1, #12	@,
	bl	leave_observation.constprop.0		@
@ src/game/rules.c:332:     if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
	mov	r1, #12	@,
	bl	sound		@
	b	.L491		@
.L723:
@ src/game/rules.c:222:         if(g->save_request) return 0; /* the kernel is still answering */
	ldr	r3, [r0, #396]	@ _5, g_232(D)->save_request
@ src/game/rules.c:222:         if(g->save_request) return 0; /* the kernel is still answering */
	cmp	r3, #0	@ _5,
	bne	.L716		@,
@ src/game/rules.c:223:         if(g->menu_screen==5) g->menu_screen=0;
	ldr	r2, [r0, #392]	@ _6, g_232(D)->menu_screen
@ src/game/rules.c:223:         if(g->menu_screen==5) g->menu_screen=0;
	cmp	r2, #5	@ _6,
	beq	.L722		@,
@ src/game/rules.c:224:         else if(g->menu_screen==6) g->menu_screen=1;
	ldr	r2, [r0, #392]	@ _7, g_232(D)->menu_screen
@ src/game/rules.c:224:         else if(g->menu_screen==6) g->menu_screen=1;
	cmp	r2, #6	@ _7,
@ src/game/rules.c:224:         else if(g->menu_screen==6) g->menu_screen=1;
	moveq	r3, #1	@ tmp504,
@ src/game/rules.c:224:         else if(g->menu_screen==6) g->menu_screen=1;
	beq	.L722		@,
@ src/game/rules.c:225:         else if(g->menu_screen==7) g->menu_screen=2;
	ldr	r2, [r0, #392]	@ _8, g_232(D)->menu_screen
@ src/game/rules.c:225:         else if(g->menu_screen==7) g->menu_screen=2;
	cmp	r2, #7	@ _8,
@ src/game/rules.c:225:         else if(g->menu_screen==7) g->menu_screen=2;
	moveq	r3, #2	@ tmp505,
	streq	r3, [r0, #392]	@ tmp505,
@ src/game/rules.c:225:         else if(g->menu_screen==7) g->menu_screen=2;
	beq	.L718		@,
@ src/game/rules.c:226:         else if(g->menu_screen==3) g->menu_screen=0; /* save finished; quit resets the ROM */
	ldr	r2, [r0, #392]	@ _9, g_232(D)->menu_screen
@ src/game/rules.c:226:         else if(g->menu_screen==3) g->menu_screen=0; /* save finished; quit resets the ROM */
	cmp	r2, #3	@ _9,
	beq	.L722		@,
@ src/game/rules.c:227:         else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
	ldr	r3, [r0, #392]	@ _10, g_232(D)->menu_screen
@ src/game/rules.c:227:         else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
	cmp	r3, #4	@ _10,
	beq	.L732		@,
.L716:
@ src/game/rules.c:218:     if(g->phase==RESTART_CONFIRM)return 0;
	mov	r0, #0	@ <retval>,
	bx	lr	@
.L724:
@ src/game/rules.c:237:         unsigned old_mark=g->sea_mark_ticks;
	ldr	r4, [r0, #456]	@ old_mark, g_232(D)->sea_mark_ticks
@ src/game/rules.c:238:         g->sea_clock++;
	ldr	r3, [r0, #440]	@ _24, g_232(D)->sea_clock
@ src/game/rules.c:238:         g->sea_clock++;
	add	r3, r3, #1	@ _25, _24,
	str	r3, [r0, #440]	@ _25, g_232(D)->sea_clock
@ src/game/rules.c:241:         if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
	ldr	r3, [r0, #472]	@ i, g_232(D)->sea_event
@ src/game/rules.c:241:         if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
	cmp	r3, #0	@ i,
	bne	.L503		@,
@ src/game/rules.c:241:         if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
	ldr	r2, [r0, #440]	@ _27, g_232(D)->sea_clock
@ src/game/rules.c:241:         if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
	cmp	r2, #420	@ _27,
	beq	.L733		@,
.L503:
@ src/game/rules.c:249:         if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {
	tst	r1, #48	@ held,
	beq	.L511		@,
@ src/game/rules.c:249:         if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {
	ldr	r3, [r0, #440]	@ _43, g_232(D)->sea_clock
@ src/game/rules.c:249:         if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {
	tst	r3, #3	@ _43,
	beq	.L734		@,
.L511:
@ src/game/rules.c:253:         if (g->sea_mark_ticks) g->sea_mark_ticks--;
	ldr	r3, [r0, #456]	@ _54, g_232(D)->sea_mark_ticks
@ src/game/rules.c:253:         if (g->sea_mark_ticks) g->sea_mark_ticks--;
	cmp	r3, #0	@ _54,
@ src/game/rules.c:253:         if (g->sea_mark_ticks) g->sea_mark_ticks--;
	ldrne	r3, [r0, #456]	@ _55, g_232(D)->sea_mark_ticks
@ src/game/rules.c:253:         if (g->sea_mark_ticks) g->sea_mark_ticks--;
	subne	r3, r3, #1	@ _56, _55,
	strne	r3, [r0, #456]	@ _56, g_232(D)->sea_mark_ticks
@ src/game/rules.c:254:         if (g->sea_spawn) g->sea_spawn--;
	ldr	r3, [r0, #452]	@ i, g_232(D)->sea_spawn
@ src/game/rules.c:254:         if (g->sea_spawn) g->sea_spawn--;
	cmp	r3, #0	@ i,
	beq	.L515		@,
@ src/game/rules.c:254:         if (g->sea_spawn) g->sea_spawn--;
	ldr	r3, [r0, #452]	@ _58, g_232(D)->sea_spawn
@ src/game/rules.c:254:         if (g->sea_spawn) g->sea_spawn--;
	sub	r3, r3, #1	@ _59, _58,
	str	r3, [r0, #452]	@ _59,
.L516:
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	mov	r3, #0	@ i,
@ src/game/rules.c:267:             if (px<-52 || px>292) g->flock[i].state=SEA_GONE;
	mov	lr, #2	@ tmp869,
.L532:
@ src/game/rules.c:259:             if (g->flock[i].state==SEA_GONE) continue;
	add	r2, r3, r3, lsl #1	@ tmp658, i, i,
	add	r2, r0, r2, lsl #3	@ tmp660, g, tmp658,
	ldr	ip, [r2, #500]	@ _68, g_232(D)->flock[i_347].state
@ src/game/rules.c:259:             if (g->flock[i].state==SEA_GONE) continue;
	cmp	ip, #2	@ _68,
@ src/game/rules.c:266:             int32_t px=g->flock[i].x>>4;
	mov	r1, r2	@ tmp707, tmp660
@ src/game/rules.c:258:         for (unsigned i=0;i<SEA_FLOCK;i++) {
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:259:             if (g->flock[i].state==SEA_GONE) continue;
	beq	.L528		@,
@ src/game/rules.c:260:             if ((g->sea_clock&1u)) continue; /* the flock steps with the view */
	ldr	ip, [r0, #440]	@ _69, g_232(D)->sea_clock
@ src/game/rules.c:260:             if ((g->sea_clock&1u)) continue; /* the flock steps with the view */
	tst	ip, #1	@ _69,
	bne	.L528		@,
@ src/game/rules.c:261:             g->flock[i].x+=(int32_t)g->flock[i].speed;
	ldr	ip, [r2, #492]	@ _71, g_232(D)->flock[i_347].speed
@ src/game/rules.c:261:             g->flock[i].x+=(int32_t)g->flock[i].speed;
	ldr	r5, [r2, #480]	@ _72, g_232(D)->flock[i_347].x
@ src/game/rules.c:261:             g->flock[i].x+=(int32_t)g->flock[i].speed;
	add	ip, ip, r5	@ _73, _71, _72
	str	ip, [r2, #480]	@ _73, g_232(D)->flock[i_347].x
@ src/game/rules.c:262:             if(g->sea_route && !(g->sea_clock&7u)) {
	ldr	ip, [r0, #468]	@ _74, g_232(D)->sea_route
@ src/game/rules.c:262:             if(g->sea_route && !(g->sea_clock&7u)) {
	cmp	ip, #0	@ _74,
	beq	.L530		@,
@ src/game/rules.c:262:             if(g->sea_route && !(g->sea_clock&7u)) {
	ldr	ip, [r0, #440]	@ _75, g_232(D)->sea_clock
@ src/game/rules.c:262:             if(g->sea_route && !(g->sea_clock&7u)) {
	tst	ip, #7	@ _75,
	bne	.L530		@,
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	ldr	ip, [r2, #484]	@ _77, g_232(D)->flock[i_347].y
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	ldr	r6, [r0, #440]	@ _78, g_232(D)->sea_clock
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	ldr	r5, [r2, #496]	@ _80, g_232(D)->flock[i_347].species
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	add	r5, r5, r6, lsr #3	@ _81, _80, _78,
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	tst	r5, #8	@ _81,
	mvnne	r5, #0	@ iftmp.32_199,
	moveq	r5, #1	@ iftmp.32_199,
@ src/game/rules.c:263:                 int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
	add	ip, ip, r5	@ _303, _77, iftmp.32_199
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	ip, #108	@ _303,
	movge	ip, #108	@ _303,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	ip, #44	@ _303,
	movlt	ip, #44	@ _303,
@ src/game/rules.c:264:                 g->flock[i].y=bounded(y,44,108);
	str	ip, [r2, #484]	@ _303, g_232(D)->flock[i_347].y
.L530:
@ src/game/rules.c:266:             int32_t px=g->flock[i].x>>4;
	ldr	r2, [r1, #480]	@ _83, g_232(D)->flock[i_347].x
@ src/game/rules.c:266:             int32_t px=g->flock[i].x>>4;
	asr	r2, r2, #4	@ px_307, _83,
@ src/game/rules.c:267:             if (px<-52 || px>292) g->flock[i].state=SEA_GONE;
	add	r2, r2, #52	@ _85, px_307,
@ src/game/rules.c:267:             if (px<-52 || px>292) g->flock[i].state=SEA_GONE;
	cmp	r2, #344	@ _85,
@ src/game/rules.c:267:             if (px<-52 || px>292) g->flock[i].state=SEA_GONE;
	strhi	lr, [r1, #500]	@ tmp869, g_232(D)->flock[i_347].state
.L528:
@ src/game/rules.c:258:         for (unsigned i=0;i<SEA_FLOCK;i++) {
	cmp	r3, #6	@ i,
	bne	.L532		@,
@ src/game/expedition.h:40:     if(g->deck_last)g->deck_last--;
	ldr	r3, [r0, #712]	@ _380, g_232(D)->deck_last
@ src/game/expedition.h:40:     if(g->deck_last)g->deck_last--;
	cmp	r3, #0	@ _380,
@ src/game/expedition.h:40:     if(g->deck_last)g->deck_last--;
	ldrne	r3, [r0, #712]	@ _381, g_232(D)->deck_last
@ src/game/expedition.h:40:     if(g->deck_last)g->deck_last--;
	subne	r3, r3, #1	@ _382, _381,
	strne	r3, [r0, #712]	@ _382, g_232(D)->deck_last
@ src/game/expedition.h:41:     if(!g->sea_route)return;
	ldr	r3, [r0, #468]	@ _383, g_232(D)->sea_route
@ src/game/expedition.h:41:     if(!g->sea_route)return;
	cmp	r3, #0	@ _383,
	beq	.L536		@,
@ src/game/expedition.h:44:     g->deck_hint=0;
	mov	ip, #0	@ tmp718,
@ src/game/expedition.h:42:     int cx=SEA_CENTER_X+g->sea_pan, close=99999, nearest=99999;
	ldr	lr, .L748	@ close,
@ src/game/expedition.h:45:     for(unsigned i=0;i<SEA_FLOCK;i++) {
	mov	r2, ip	@ _217, next
@ src/game/expedition.h:42:     int cx=SEA_CENTER_X+g->sea_pan, close=99999, nearest=99999;
	mov	r5, lr	@ nearest, close
@ src/game/expedition.h:42:     int cx=SEA_CENTER_X+g->sea_pan, close=99999, nearest=99999;
	ldr	r6, [r0, #624]	@ _384, g_232(D)->sea_pan
@ src/game/expedition.h:44:     g->deck_hint=0;
	str	ip, [r0, #716]	@ tmp718, g_232(D)->deck_hint
@ src/game/expedition.h:42:     int cx=SEA_CENTER_X+g->sea_pan, close=99999, nearest=99999;
	add	r6, r6, #120	@ cx, _384,
.L540:
@ src/game/expedition.h:46:         if(g->flock[i].state!=SEA_MARK)continue;
	add	r3, r2, r2, lsl #1	@ tmp721, _217, _217,
	add	r3, r0, r3, lsl #3	@ tmp723, g, tmp721,
	ldr	r3, [r3, #500]	@ _387, g_232(D)->flock[i_263].state
@ src/game/expedition.h:46:         if(g->flock[i].state!=SEA_MARK)continue;
	cmp	r3, #0	@ _387,
@ src/game/expedition.h:46:         if(g->flock[i].state!=SEA_MARK)continue;
	mov	r3, r2	@ _217, _217
@ src/game/expedition.h:51:             g->deck_hint=i+1;
	add	r2, r2, #1	@ _217, _217,
@ src/game/expedition.h:46:         if(g->flock[i].state!=SEA_MARK)continue;
	bne	.L537		@,
@ src/game/expedition.h:47:         int x=(g->flock[i].x>>4)-cx, y=(int)g->flock[i].y-SEA_CENTER_Y;
	add	r3, r3, r3, lsl #1	@ tmp727, _217, _217,
	add	r1, r0, r3, lsl #3	@ tmp729, g, tmp727,
	ldr	r3, [r1, #480]	@ _388, g_232(D)->flock[i_523].x
@ src/game/expedition.h:47:         int x=(g->flock[i].x>>4)-cx, y=(int)g->flock[i].y-SEA_CENTER_Y;
	ldr	r1, [r1, #484]	@ _391, g_232(D)->flock[i_523].y
@ src/game/expedition.h:47:         int x=(g->flock[i].x>>4)-cx, y=(int)g->flock[i].y-SEA_CENTER_Y;
	sub	r1, r1, #80	@ y, _391,
@ src/game/expedition.h:48:         int d=x*x+y*y;
	mov	r7, r1	@ _394, y
	mul	r7, r1, r7	@ _394, y, _394
@ src/game/expedition.h:47:         int x=(g->flock[i].x>>4)-cx, y=(int)g->flock[i].y-SEA_CENTER_Y;
	rsb	r3, r6, r3, asr #4	@ x, cx, _388,
@ src/game/expedition.h:48:         int d=x*x+y*y;
	mov	r1, r7	@ _394, _394
@ src/game/expedition.h:48:         int d=x*x+y*y;
	mov	r7, r3	@ d, x
	mla	r7, r3, r7, r1	@ d, x, d, _394
@ src/game/expedition.h:49:         if(d<nearest) {
	cmp	r5, r7	@ nearest, d
@ src/game/expedition.h:50:             nearest=d;
	movgt	r5, r7	@ nearest, d
@ src/game/expedition.h:51:             g->deck_hint=i+1;
	strgt	r2, [r0, #716]	@ _217, g_232(D)->deck_hint
@ src/game/expedition.h:53:         if(d<close && d<=(g->scope?14*14:26*26)) {close=d;next=i+1;}
	cmp	lr, r7	@ close, d
	ble	.L537		@,
@ src/game/expedition.h:53:         if(d<close && d<=(g->scope?14*14:26*26)) {close=d;next=i+1;}
	ldr	r1, [r0, #432]	@ _399, g_232(D)->scope
@ src/game/expedition.h:53:         if(d<close && d<=(g->scope?14*14:26*26)) {close=d;next=i+1;}
	cmp	r1, #0	@ _399,
	moveq	r1, #676	@ iftmp.44_400,
	movne	r1, #196	@ iftmp.44_400,
@ src/game/expedition.h:53:         if(d<close && d<=(g->scope?14*14:26*26)) {close=d;next=i+1;}
	cmp	r7, r1	@ d, iftmp.44_400
	movle	lr, r7	@ close, d
	movle	ip, r2	@ next, _217
.L537:
@ src/game/expedition.h:45:     for(unsigned i=0;i<SEA_FLOCK;i++) {
	cmp	r2, #6	@ _217,
	bne	.L540		@,
@ src/game/expedition.h:55:     if(!next || next!=g->deck_target) {
	cmp	ip, #0	@ next,
	bne	.L735		@,
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	ldr	r3, [r0, #624]	@ _521, g_232(D)->sea_pan
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	str	r3, [r0, #1432]	@ _521, g_232(D)->deck_origin
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	str	ip, [r0, #704]	@ next, g_232(D)->deck_hold
@ src/game/expedition.h:58:     g->deck_target=next;
	str	ip, [r0, #700]	@ next, g_232(D)->deck_target
.L536:
@ src/game/rules.c:270:         if (g->sea_clock>=SEA_SESSION_TICKS) sea_finish_session(g);
	ldr	r3, [r0, #440]	@ _86, g_232(D)->sea_clock
@ src/game/rules.c:270:         if (g->sea_clock>=SEA_SESSION_TICKS) sea_finish_session(g);
	cmp	r3, #900	@ _86,
	bcs	.L736		@,
.L545:
@ src/game/rules.c:271:         return (g->sea_clock&3u)==0 || old_mark==1 || g->phase!=SEAWATCH;
	ldr	r3, [r0, #440]	@ _87, g_232(D)->sea_clock
@ src/game/rules.c:271:         return (g->sea_clock&3u)==0 || old_mark==1 || g->phase!=SEAWATCH;
	and	r3, r3, #3	@ tmp745, _87,
@ src/game/rules.c:271:         return (g->sea_clock&3u)==0 || old_mark==1 || g->phase!=SEAWATCH;
	cmp	r3, #0	@ tmp745,
	cmpne	r4, #1	@, old_mark,
	bne	.L737		@,
.L491:
@ src/game/rules.c:229:         return 1;
	mov	r0, #1	@ <retval>,
@ src/game/rules.c:334: }
	pop	{r4, r5, r6, r7, r8, lr}	@
	bx	lr	@
.L728:
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	ldr	r3, [r0, #356]	@ _140, g_232(D)->idle_ticks
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	add	r3, r3, #1	@ _141, _140,
	str	r3, [r0, #356]	@ _141, g_232(D)->idle_ticks
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	ldr	r0, [r0, #356]	@ _142, g_232(D)->idle_ticks
@ src/game/rules.c:301:     if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
	mvn	r0, r0	@ _240, _142
	and	r0, r0, #1	@ <retval>, _240,
.L485:
@ src/game/rules.c:334: }
	pop	{r4, r5, r6, r7, r8, lr}	@
	bx	lr	@
.L738:
@ src/game/rules.c:139:     for (unsigned i=0;i<SEA_FLOCK;i++) {
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:139:     for (unsigned i=0;i<SEA_FLOCK;i++) {
	cmp	r3, #6	@ i,
	beq	.L518		@,
.L515:
@ src/game/rules.c:140:         if (g->flock[i].state!=SEA_GONE) continue;
	add	r2, r3, r3, lsl #1	@ tmp523, i, i,
	add	r2, r0, r2, lsl #3	@ tmp525, g, tmp523,
	ldr	r2, [r2, #500]	@ _338, g_232(D)->flock[i_327].state
@ src/game/rules.c:140:         if (g->flock[i].state!=SEA_GONE) continue;
	cmp	r2, #2	@ _338,
@ src/game/rules.c:140:         if (g->flock[i].state!=SEA_GONE) continue;
	lsl	ip, r3, #1	@ tmp865, i,
@ src/game/rules.c:140:         if (g->flock[i].state!=SEA_GONE) continue;
	bne	.L738		@,
@ src/game/rules.c:141:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, [r0, #88]	@ _340, g_232(D)->random_state
@ src/game/rules.c:141:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	lr, .L748+4	@ tmp528,
@ src/game/rules.c:141:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r2, .L748+8	@ tmp529,
	mla	r2, lr, r1, r2	@ _342, tmp528, _340, _342
@ src/game/rules.c:141:         g->random_state=g->random_state*1664525u+1013904223u;
	str	r2, [r0, #88]	@ _342, g_232(D)->random_state
@ src/game/rules.c:142:         uint32_t r=g->random_state;
	ldr	r2, [r0, #88]	@ r, g_232(D)->random_state
@ src/game/rules.c:143:         g->flock[i].species=sea_pick(r>>24,g->sea_day,g->sea_route);
	ldr	r1, [r0, #436]	@ _345, g_232(D)->sea_day
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	cmp	r1, #3	@ _345,
@ src/game/rules.c:143:         g->flock[i].species=sea_pick(r>>24,g->sea_day,g->sea_route);
	ldr	lr, [r0, #468]	@ _346, g_232(D)->sea_route
@ src/game/rules.c:143:         g->flock[i].species=sea_pick(r>>24,g->sea_day,g->sea_route);
	lsr	r1, r2, #24	@ _344, r,
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	beq	.L739		@,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	cmp	lr, #1	@ _346,
	beq	.L740		@,
@ src/game/rules.c:135:     if(route==0)return inshore[seed&15u];
	cmp	lr, #0	@ _346,
@ src/game/rules.c:135:     if(route==0)return inshore[seed&15u];
	ldr	lr, .L748+12	@ tmp537,
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	and	r1, r1, #15	@ _192, _344,
@ src/game/rules.c:135:     if(route==0)return inshore[seed&15u];
	add	r1, lr, r1	@ tmp538, tmp537, _192
	ldrbeq	lr, [r1, #1660]	@ zero_extendqisi2	@ _377, inshore[_192]
@ src/game/rules.c:136:     return table[seed&15u];
	ldrbne	lr, [r1, #1676]	@ zero_extendqisi2	@ _377, table[_192]
.L520:
@ src/game/rules.c:143:         g->flock[i].species=sea_pick(r>>24,g->sea_day,g->sea_route);
	add	r1, ip, r3	@ tmp543, tmp865, i
	add	r1, r0, r1, lsl #3	@ tmp545, g, tmp543,
	str	lr, [r1, #496]	@ _377, g_232(D)->flock[i_327].species
@ src/game/rules.c:144:         g->flock[i].size=(r>>16)&3u;
	lsr	lr, r2, #16	@ _348, r,
@ src/game/rules.c:144:         g->flock[i].size=(r>>16)&3u;
	and	lr, lr, #3	@ _349, _348,
@ src/game/rules.c:144:         g->flock[i].size=(r>>16)&3u;
	str	lr, [r1, #488]	@ _349, g_232(D)->flock[i_327].size
@ src/game/rules.c:145:         if (g->flock[i].size==3) g->flock[i].size=1;
	ldr	lr, [r1, #488]	@ _350, g_232(D)->flock[i_327].size
@ src/game/rules.c:145:         if (g->flock[i].size==3) g->flock[i].size=1;
	cmp	lr, #3	@ _350,
@ src/game/rules.c:145:         if (g->flock[i].size==3) g->flock[i].size=1;
	moveq	lr, #1	@ tmp566,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	add	r3, ip, r3	@ tmp866, tmp865, i
@ src/game/rules.c:147:         g->flock[i].state=SEA_MARK;
	mov	ip, #0	@ tmp602,
@ src/game/rules.c:145:         if (g->flock[i].size==3) g->flock[i].size=1;
	streq	lr, [r1, #488]	@ tmp566, g_232(D)->flock[i_327].size
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	ldr	r1, .L748+16	@ tmp570,
@ src/game/rules.c:149:         if (r&0x8000u) { /* from the left, flying right */
	tst	r2, #32768	@ r,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	lsr	r2, r2, #8	@ _351, r,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	umull	lr, r1, r2, r1	@ tmp879, tmp569, _351, tmp569
	lsr	r1, r1, #4	@ tmp568, tmp569,
	add	lr, r1, r1, lsl #1	@ tmp573, tmp568, tmp568,
	add	r1, r1, lr, lsl #2	@ tmp575, tmp568, tmp573,
	sub	r2, r2, r1, lsl #2	@ _352, _351, tmp575,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	add	r3, r0, r3, lsl #3	@ tmp594, g, tmp866,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	add	r2, r2, #44	@ _354, _352,
@ src/game/rules.c:146:         g->flock[i].y=(int32_t)(44+((r>>8)%52u));
	str	r2, [r3, #484]	@ _354, g_232(D)->flock[i_327].y
@ src/game/rules.c:147:         g->flock[i].state=SEA_MARK;
	str	ip, [r3, #500]	@ tmp602, g_232(D)->flock[i_327].state
@ src/game/rules.c:149:         if (r&0x8000u) { /* from the left, flying right */
	beq	.L524		@,
@ src/game/rules.c:150:             g->flock[i].x=-30*16;
	ldr	r2, .L748+20	@ tmp610,
	str	r2, [r3, #480]	@ tmp610, g_232(D)->flock[i_327].x
@ src/game/rules.c:151:             g->flock[i].speed=(uint32_t)(20+g->flock[i].size*14);
	ldr	r2, [r3, #488]	@ _356, g_232(D)->flock[i_327].size
@ src/game/rules.c:151:             g->flock[i].speed=(uint32_t)(20+g->flock[i].size*14);
	rsb	r2, r2, r2, lsl #3	@ _357, _356, _356,
	lsl	r2, r2, #1	@ tmp620, _357,
@ src/game/rules.c:151:             g->flock[i].speed=(uint32_t)(20+g->flock[i].size*14);
	add	r2, r2, #20	@ _358, tmp620,
@ src/game/rules.c:151:             g->flock[i].speed=(uint32_t)(20+g->flock[i].size*14);
	str	r2, [r3, #492]	@ _358,
.L518:
@ src/game/rules.c:255:         else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r2, [r0, #88]	@ _60, g_232(D)->random_state
@ src/game/rules.c:255:         else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, .L748+4	@ tmp652,
@ src/game/rules.c:255:         else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r3, .L748+8	@ tmp653,
	mla	r3, r1, r2, r3	@ _62, tmp652, _60, _62
@ src/game/rules.c:255:         else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;
	str	r3, [r0, #88]	@ _62, g_232(D)->random_state
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	ldr	r3, [r0, #436]	@ _63, g_232(D)->sea_day
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	cmp	r3, #3	@ _63,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	ldr	r3, [r0, #88]	@ _64,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	andeq	r3, r3, #127	@ _65, _64,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	andne	r3, r3, #63	@ _67, _66,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	addeq	r3, r3, #240	@ iftmp.31_198, _65,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	addne	r3, r3, #55	@ iftmp.31_198, _67,
@ src/game/rules.c:257:                g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
	str	r3, [r0, #452]	@ iftmp.31_198,
	b	.L516		@
.L588:
@ src/game/rules.c:314:         ++g->flight_ticks;
	ldr	r3, [r0, #96]	@ _162, g_232(D)->flight_ticks
@ src/game/rules.c:314:         ++g->flight_ticks;
	add	r3, r3, #1	@ _163, _162,
	str	r3, [r0, #96]	@ _163, g_232(D)->flight_ticks
@ src/game/rules.c:315:         if(!(g->flight_ticks%FOCUS_PERIOD)) {
	ldr	r3, [r0, #96]	@ _164, g_232(D)->flight_ticks
@ src/game/rules.c:315:         if(!(g->flight_ticks%FOCUS_PERIOD)) {
	tst	r3, #3	@ _164,
	beq	.L741		@,
.L590:
@ src/game/rules.c:319:         if(g->phase==FRAMING) return 0;
	ldr	r3, [r0, #4]	@ _167, g_232(D)->phase
@ src/game/rules.c:319:         if(g->phase==FRAMING) return 0;
	cmp	r3, #6	@ _167,
	bne	.L589		@,
.L489:
@ src/game/rules.c:218:     if(g->phase==RESTART_CONFIRM)return 0;
	mov	r0, #0	@ <retval>,
@ src/game/rules.c:334: }
	pop	{r4, r5, r6, r7, r8, lr}	@
	bx	lr	@
.L732:
@ src/game/rules.c:227:         else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
	ldr	r3, [r0, #400]	@ _11, g_232(D)->save_result
@ src/game/rules.c:227:         else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
	cmp	r3, #2	@ _11,
	movne	r3, #2	@ iftmp.24_194,
	moveq	r3, #11	@ iftmp.24_194,
.L722:
@ src/game/rules.c:227:         else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
	str	r3, [r0, #392]	@ iftmp.24_194,
.L718:
@ src/game/rules.c:229:         return 1;
	mov	r0, #1	@ <retval>,
@ src/game/rules.c:334: }
	bx	lr	@
.L726:
@ src/game/rules.c:275:         if (g->finale_ticks) g->finale_ticks--;
	ldr	r3, [r0, #640]	@ _92, g_232(D)->finale_ticks
@ src/game/rules.c:275:         if (g->finale_ticks) g->finale_ticks--;
	cmp	r3, #0	@ _92,
@ src/game/rules.c:275:         if (g->finale_ticks) g->finale_ticks--;
	ldrne	r3, [r0, #640]	@ _93, g_232(D)->finale_ticks
@ src/game/rules.c:275:         if (g->finale_ticks) g->finale_ticks--;
	subne	r3, r3, #1	@ _94, _93,
	strne	r3, [r0, #640]	@ _94, g_232(D)->finale_ticks
@ src/game/rules.c:276:         if (!g->finale_ticks) {
	ldr	r3, [r0, #640]	@ _95, g_232(D)->finale_ticks
@ src/game/rules.c:276:         if (!g->finale_ticks) {
	cmp	r3, #0	@ _95,
@ src/game/rules.c:278:             g->phase=OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	moveq	r3, #2	@ tmp758,
@ src/game/rules.c:278:             g->phase=OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	moveq	r2, #7	@ tmp757,
	streq	r2, [r0, #4]	@ tmp757, g_232(D)->phase
@ src/game/rules.c:278:             g->phase=OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	streq	r3, [r0, #300]	@ tmp758, g_232(D)->notice
@ src/game/rules.c:280:         return (g->finale_ticks&1u)==0 || g->phase==OVERWORLD;
	ldr	r3, [r0, #640]	@ _96, g_232(D)->finale_ticks
@ src/game/rules.c:280:         return (g->finale_ticks&1u)==0 || g->phase==OVERWORLD;
	tst	r3, #1	@ _96,
	beq	.L491		@,
@ src/game/rules.c:280:         return (g->finale_ticks&1u)==0 || g->phase==OVERWORLD;
	ldr	r0, [r0, #4]	@ _98, g_232(D)->phase
@ src/game/rules.c:280:         return (g->finale_ticks&1u)==0 || g->phase==OVERWORLD;
	sub	r3, r0, #7	@, _98,
	rsbs	r0, r3, #0	@ <retval>,,
	adc	r0, r0, r3	@ <retval>, <retval>,
	b	.L485		@
.L727:
@ src/game/rules.c:283:         g->idle_ticks++;
	ldr	r3, [r0, #356]	@ _100, g_232(D)->idle_ticks
@ src/game/rules.c:283:         g->idle_ticks++;
	add	r3, r3, #1	@ _101, _100,
	str	r3, [r0, #356]	@ _101, g_232(D)->idle_ticks
@ src/game/rules.c:284:         g->encounter_ticks++;
	ldr	r3, [r0, #836]	@ _102, g_232(D)->encounter_ticks
@ src/game/rules.c:284:         g->encounter_ticks++;
	add	r3, r3, #1	@ _103, _102,
	str	r3, [r0, #836]	@ _103, g_232(D)->encounter_ticks
@ src/game/rules.c:285:         if(g->trail_mode && !field_search_visible(g)) {
	ldr	r3, [r0, #764]	@ _104, g_232(D)->trail_mode
@ src/game/rules.c:285:         if(g->trail_mode && !field_search_visible(g)) {
	cmp	r3, #0	@ _104,
	bne	.L742		@,
.L555:
@ src/game/rules.c:291:         if((g->idle_ticks%6u)==0) {
	ldr	r2, [r0, #356]	@ _112, g_232(D)->idle_ticks
	add	r3, r2, r2, lsl #2	@ tmp783, _112, _112,
	add	r3, r3, r3, lsl #4	@ tmp785, tmp783, tmp783,
	add	r3, r3, r3, lsl #8	@ tmp787, tmp785, tmp785,
@ src/game/rules.c:291:         if((g->idle_ticks%6u)==0) {
	ldr	r1, .L748+24	@ tmp793,
@ src/game/rules.c:291:         if((g->idle_ticks%6u)==0) {
	add	r3, r3, r3, lsl #16	@ tmp789, tmp787, tmp787,
	add	r2, r2, r3, lsl #1	@ tmp791, _112, tmp789,
@ src/game/rules.c:291:         if((g->idle_ticks%6u)==0) {
	cmp	r1, r2, ror #1	@ tmp793, tmp791,
	bcc	.L564		@,
@ src/game/rules.c:292:             g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r2, [r0, #88]	@ _114, g_232(D)->random_state
@ src/game/rules.c:292:             g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, .L748+4	@ tmp795,
@ src/game/rules.c:292:             g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r3, .L748+8	@ tmp796,
	mla	r3, r1, r2, r3	@ _116, tmp795, _114, _116
@ src/game/rules.c:292:             g->random_state=g->random_state*1664525u+1013904223u;
	str	r3, [r0, #88]	@ _116, g_232(D)->random_state
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	ldr	r3, [r0, #88]	@ _117, g_232(D)->random_state
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	lsr	r3, r3, #17	@ _118, _117,
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	ldr	r2, [r0, #100]	@ _120, g_232(D)->bird_x
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	and	r3, r3, #7	@ _328, _118,
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	sub	r3, r3, #3	@ _265, _328,
@ src/game/rules.c:293:             g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
	add	r3, r3, r2	@ _121, _265, _120
	str	r3, [r0, #100]	@ _121, g_232(D)->bird_x
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	ldr	r3, [r0, #88]	@ _122, g_232(D)->random_state
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	lsr	r3, r3, #26	@ _123, _122,
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	ldr	r2, [r0, #104]	@ _126, g_232(D)->bird_y
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	and	r3, r3, #7	@ _326, _123,
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	sub	r3, r3, #3	@ _267, _326,
@ src/game/rules.c:294:             g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
	add	r3, r3, r2	@ _127, _267, _126
	str	r3, [r0, #104]	@ _127, g_232(D)->bird_y
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	ldr	r3, [r0, #764]	@ _128, g_232(D)->trail_mode
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	cmp	r3, #0	@ _128,
	beq	.L565		@,
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	ldr	r3, [r0, #760]	@ _129, g_232(D)->weather
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	cmp	r3, #1	@ _129,
	bne	.L565		@,
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	ldr	r2, [r0, #356]	@ _130, g_232(D)->idle_ticks
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	tst	r2, #32	@ _130,
	mvneq	r2, #2	@ iftmp.37_203,
	movne	r2, #3	@ iftmp.37_203,
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	ldr	r3, [r0, #100]	@ _132, g_232(D)->bird_x
@ src/game/rules.c:295:             if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
	add	r3, r3, r2	@ _133, _132, iftmp.37_203
	str	r3, [r0, #100]	@ _133, g_232(D)->bird_x
.L565:
@ src/game/rules.c:296:             g->bird_x=bounded(g->bird_x,-PAN_X,PAN_X);
	ldr	r3, [r0, #100]	@ _134, g_232(D)->bird_x
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r3, #96	@ _134,
	movge	r3, #96	@ _124,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	mvn	r1, #95	@ tmp804,
	cmp	r3, r1	@ _124, tmp804
	movlt	r3, r1	@ _124, tmp804
@ src/game/rules.c:296:             g->bird_x=bounded(g->bird_x,-PAN_X,PAN_X);
	str	r3, [r0, #100]	@ _124, g_232(D)->bird_x
@ src/game/rules.c:297:             g->bird_y=bounded(g->bird_y,-PAN_Y,PAN_Y);
	ldr	r3, [r0, #104]	@ _135, g_232(D)->bird_y
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r3, #40	@ _135,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	mvn	r2, #39	@ tmp805,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	movge	r3, #40	@ _131,
@ src/game/rules.c:74:     return value<low?low:(value>high?high:value);
	cmp	r3, r2	@ _131, tmp805
	movlt	r3, r2	@ _131, tmp805
@ src/game/rules.c:297:             g->bird_y=bounded(g->bird_y,-PAN_Y,PAN_Y);
	str	r3, [r0, #104]	@ _131, g_232(D)->bird_y
.L564:
@ src/game/rules.c:299:         return (g->idle_ticks%4)==0;
	ldr	r3, [r0, #356]	@ _136, g_232(D)->idle_ticks
@ src/game/rules.c:299:         return (g->idle_ticks%4)==0;
	tst	r3, #3	@ _136,
	moveq	r0, #1	@ <retval>,
	movne	r0, #0	@ <retval>,
	b	.L485		@
.L735:
@ src/game/expedition.h:55:     if(!next || next!=g->deck_target) {
	ldr	r3, [r0, #700]	@ _404, g_232(D)->deck_target
@ src/game/expedition.h:55:     if(!next || next!=g->deck_target) {
	cmp	r3, ip	@ _404, next
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	movne	r3, #0	@ tmp740,
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	ldrne	r2, [r0, #624]	@ _200, g_232(D)->sea_pan
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	strne	r2, [r0, #1432]	@ _200, g_232(D)->deck_origin
@ src/game/expedition.h:56:         g->deck_origin=g->sea_pan;g->deck_hold=0;
	strne	r3, [r0, #704]	@ tmp740, g_232(D)->deck_hold
@ src/game/expedition.h:58:     g->deck_target=next;
	str	ip, [r0, #700]	@ next,
@ src/game/expedition.h:59:     if(next && g->deck_hold<24)g->deck_hold++;
	ldr	r3, [r0, #704]	@ _406, g_232(D)->deck_hold
@ src/game/expedition.h:59:     if(next && g->deck_hold<24)g->deck_hold++;
	cmp	r3, #23	@ _406,
@ src/game/expedition.h:59:     if(next && g->deck_hold<24)g->deck_hold++;
	ldrls	r3, [r0, #704]	@ _407, g_232(D)->deck_hold
@ src/game/expedition.h:59:     if(next && g->deck_hold<24)g->deck_hold++;
	addls	r3, r3, #1	@ _408, _407,
	strls	r3, [r0, #704]	@ _408, g_232(D)->deck_hold
	b	.L536		@
.L734:
@ src/game/rules.c:250:             int dx=!!(held&KEY_RIGHT)-!!(held&KEY_LEFT);
	lsl	ip, r1, #27	@ _46, held,
@ src/game/rules.c:250:             int dx=!!(held&KEY_RIGHT)-!!(held&KEY_LEFT);
	lsr	r1, r1, #5	@ tmp514, held,
@ src/game/rules.c:251:             g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	ldr	r2, [r0, #624]	@ _51, g_232(D)->sea_pan
@ src/game/rules.c:250:             int dx=!!(held&KEY_RIGHT)-!!(held&KEY_LEFT);
	and	r3, r1, #1	@ _49, tmp514,
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	ldr	r1, [r0, #432]	@ _272, MEM[(const volatile struct GameState *)g_232(D)].scope
@ src/game/rules.c:250:             int dx=!!(held&KEY_RIGHT)-!!(held&KEY_LEFT);
	rsb	r3, r3, ip, lsr #31	@ dx_289, _49, _46,
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	cmp	r1, #0	@ _272,
@ src/game/rules.c:251:             g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	add	r3, r3, r3, lsl #1	@ _52, dx_289, dx_289,
@ src/game/rules.c:251:             g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	add	r3, r2, r3, lsl #1	@ _53, _51, _52,
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	mvneq	r2, #21	@ iftmp.41_317,
	mvnne	r2, #35	@ iftmp.41_317,
	moveq	r1, #70	@ prephitmp_386,
	movne	r1, #84	@ prephitmp_386,
@ src/game/sea_geometry.h:50:     return pan<lo?lo:(pan>hi?hi:pan);
	cmp	r3, r2	@ _53, iftmp.41_317
	blt	.L513		@,
@ src/game/sea_geometry.h:50:     return pan<lo?lo:(pan>hi?hi:pan);
	cmp	r3, r1	@ _53, prephitmp_386
	movlt	r2, r3	@ iftmp.41_317, _53
	movge	r2, r1	@ iftmp.41_317, prephitmp_386
.L513:
@ src/game/rules.c:251:             g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	str	r2, [r0, #624]	@ iftmp.41_317, g_232(D)->sea_pan
	b	.L511		@
.L742:
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [r0, #100]	@ _422, MEM[(const volatile struct GameState *)g_232(D)].bird_x
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r1, [r0, #108]	@ _423, MEM[(const volatile struct GameState *)g_232(D)].camera_x
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r1	@ dx, _422, _423
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	add	r1, r3, #80	@ _429, dx,
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	cmp	r1, #160	@ _429,
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [r0, #104]	@ _425, MEM[(const volatile struct GameState *)g_232(D)].bird_y
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	ip, [r0, #112]	@ _426, MEM[(const volatile struct GameState *)g_232(D)].camera_y
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	bhi	.L556		@,
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r2, r2, ip	@ dy, _425, _426
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	add	r1, r2, #52	@ _431, dy,
	cmp	r1, #92	@ _431,
	bhi	.L556		@,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	add	r2, r2, #6	@ near_y, dy,
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	r1, r2	@ _437, near_y
	mul	r1, r2, r1	@ _437, near_y, _437
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	cmp	r3, #0	@ dx,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	addlt	r3, r3, #34	@ iftmp.49_433, dx,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	subge	r3, r3, #34	@ iftmp.49_433, dx,
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	r2, r1	@ _437, _437
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	ip, r3	@ _438, iftmp.49_433
	mla	ip, r3, ip, r2	@ _438, iftmp.49_433, _438, _437
@ src/game/rules.c:285:         if(g->trail_mode && !field_search_visible(g)) {
	ldr	r1, .L748+28	@ tmp767,
	cmp	ip, r1	@ _438, tmp767
	ble	.L555		@,
.L556:
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	ldr	r3, [r0, #836]	@ _106, g_232(D)->encounter_ticks
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	ldr	r2, [r0, #124]	@ _107, g_232(D)->region
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	cmp	r2, #11	@ _107,
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	movhi	r2, #63	@ iftmp.36_202,
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	bhi	.L560		@,
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	ldr	r2, [r0, #124]	@ _108, g_232(D)->region
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	add	r2, r2, #328	@ tmp768, _108,
	add	r2, r2, #2	@ tmp768, tmp768,
	ldr	r2, [r0, r2, lsl #2]	@ _109, g_232(D)->friends[_108]
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	cmp	r2, #7	@ _109,
	moveq	r2, #31	@ iftmp.36_202,
	movne	r2, #63	@ iftmp.36_202,
.L560:
@ src/game/rules.c:286:             unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
	and	r3, r3, r2	@ beat, _106, iftmp.36_202
@ src/game/rules.c:287:             if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
	cmp	r3, #1	@ beat,
	beq	.L561		@,
@ src/game/rules.c:287:             if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
	cmp	r3, #15	@ beat,
	bne	.L555		@,
@ src/game/rules.c:287:             if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
	ldr	r2, [r0, #100]	@ _110, g_232(D)->bird_x
@ src/game/rules.c:287:             if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
	ldr	r3, [r0, #108]	@ _111, g_232(D)->camera_x
@ src/game/rules.c:287:             if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
	cmp	r2, r3	@ _110, _111
	ble	.L555		@,
.L561:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r3, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _442, g_232(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _443, _442,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _444, _443,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #6	@ _445, _444,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _445, g_232(D)->sound_event
.L563:
	add	r2, r0, r3, lsl #2	@ _375, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _447, MEM <volatile uint32_t> [(volatile struct GameState *)_375 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _447,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L743		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L563		@,
	b	.L555		@
.L733:
@ src/game/rules.c:242:             g->sea_event = g->sea_route==1 ? 4u : 3u;
	ldr	r2, [r0, #468]	@ _28, g_232(D)->sea_route
@ src/game/rules.c:242:             g->sea_event = g->sea_route==1 ? 4u : 3u;
	cmp	r2, #1	@ _28,
	movne	r2, #3	@ iftmp.25_195,
	moveq	r2, #4	@ iftmp.25_195,
@ src/game/rules.c:242:             g->sea_event = g->sea_route==1 ? 4u : 3u;
	str	r2, [r0, #472]	@ iftmp.25_195, g_232(D)->sea_event
@ src/game/rules.c:243:             g->sea_event_clock = g->sea_clock+SEA_EVENT_TICKS;
	ldr	r2, [r0, #440]	@ _29, g_232(D)->sea_clock
@ src/game/rules.c:243:             g->sea_event_clock = g->sea_clock+SEA_EVENT_TICKS;
	add	r2, r2, #180	@ _30, _29,
@ src/game/rules.c:243:             g->sea_event_clock = g->sea_clock+SEA_EVENT_TICKS;
	str	r2, [r0, #476]	@ _30, g_232(D)->sea_event_clock
@ src/game/rules.c:244:             g->event_points+=g->sea_event==3?2:3;
	ldr	r2, [r0, #472]	@ _31, g_232(D)->sea_event
@ src/game/rules.c:244:             g->event_points+=g->sea_event==3?2:3;
	cmp	r2, #3	@ _31,
	movne	ip, #3	@ prephitmp_446,
	moveq	ip, #2	@ prephitmp_446,
@ src/game/rules.c:244:             g->event_points+=g->sea_event==3?2:3;
	ldr	r2, [r0, #1436]	@ _32, g_232(D)->event_points
@ src/game/rules.c:244:             g->event_points+=g->sea_event==3?2:3;
	add	r2, r2, ip	@ _34, _32, prephitmp_446
	str	r2, [r0, #1436]	@ _34, g_232(D)->event_points
@ src/game/rules.c:245:             g->score += g->sea_event==3u ? 2u : 3u;
	ldr	r2, [r0, #472]	@ _35, g_232(D)->sea_event
@ src/game/rules.c:245:             g->score += g->sea_event==3u ? 2u : 3u;
	cmp	r2, #3	@ _35,
	movne	ip, #3	@ iftmp.29_197,
	moveq	ip, #2	@ iftmp.29_197,
@ src/game/rules.c:245:             g->score += g->sea_event==3u ? 2u : 3u;
	ldr	r2, [r0, #28]	@ _36, g_232(D)->score
@ src/game/rules.c:245:             g->score += g->sea_event==3u ? 2u : 3u;
	add	r2, r2, ip	@ _37, _36, iftmp.29_197
	str	r2, [r0, #28]	@ _37, g_232(D)->score
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	ldr	r2, [r0, #472]	@ _38, g_232(D)->sea_event
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	cmp	r2, #4	@ _38,
	bne	.L508		@,
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	ldr	r2, [r0, #452]	@ _39, g_232(D)->sea_spawn
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	cmp	r2, #24	@ _39,
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	ldrhi	r2, [r0, #452]	@ _40, g_232(D)->sea_spawn
@ src/game/rules.c:246:             if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
	subhi	r2, r2, #24	@ _41, _40,
	strhi	r2, [r0, #452]	@ _41, g_232(D)->sea_spawn
.L508:
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _329, g_232(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _330, _329,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _331, _330,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #17	@ _332, _331,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _332, g_232(D)->sound_event
.L510:
	add	r2, r0, r3, lsl #2	@ _33, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	ip, [r2, #664]	@ _334, MEM <volatile uint32_t> [(volatile struct GameState *)_33 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	ip, #0	@ _334,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L744		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L510		@,
	b	.L503		@
.L730:
@ src/game/rules.c:309:         ++g->idle_ticks;
	ldr	r3, [r0, #356]	@ _149, g_232(D)->idle_ticks
@ src/game/rules.c:309:         ++g->idle_ticks;
	add	r3, r3, #1	@ _150, _149,
	str	r3, [r0, #356]	@ _150, g_232(D)->idle_ticks
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	ldr	r3, [r0, #356]	@ _151, g_232(D)->idle_ticks
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	lsl	r3, r3, #23	@ _152, _151,
	lsr	r3, r3, #23	@ _152, _152,
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	cmp	r3, #128	@ _152,
	beq	.L579		@,
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	ldr	r3, [r0, #356]	@ _153, g_232(D)->idle_ticks
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	lsl	r3, r3, #23	@ _154, _153,
	lsr	r3, r3, #23	@ _154, _154,
@ src/game/rules.c:310:         if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
	cmp	r3, #192	@ _154,
	beq	.L579		@,
.L580:
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	ldr	r3, [r0, #356]	@ _155, g_232(D)->idle_ticks
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	tst	r3, #15	@ _155,
	beq	.L491		@,
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	cmp	r2, #0	@ old_banner,
	beq	.L584		@,
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	ldr	r3, [r0, #268]	@ _157, g_232(D)->badge_banner_ticks
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	cmp	r3, #0	@ _157,
	beq	.L491		@,
.L584:
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	cmp	ip, #0	@ old_flock,
	beq	.L489		@,
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	ldr	r0, [r0, #280]	@ _158, g_232(D)->flock_ticks
@ src/game/rules.c:311:         return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
	rsbs	r0, r0, #1	@ <retval>, _158,
	movcc	r0, #0	@ <retval>,
	b	.L485		@
.L725:
@ src/game/reward.h:175:     if (g->focus_ticks>REWARD_TICKS) g->focus_ticks=REWARD_TICKS;
	ldr	r3, [r0, #60]	@ _413, g_232(D)->focus_ticks
@ src/game/reward.h:175:     if (g->focus_ticks>REWARD_TICKS) g->focus_ticks=REWARD_TICKS;
	cmp	r3, #24	@ _413,
@ src/game/reward.h:175:     if (g->focus_ticks>REWARD_TICKS) g->focus_ticks=REWARD_TICKS;
	movhi	r3, #24	@ tmp753,
	strhi	r3, [r0, #60]	@ tmp753, g_232(D)->focus_ticks
@ src/game/reward.h:178:     if (!g->focus_ticks) return 0;
	ldr	r3, [r0, #60]	@ _414, g_232(D)->focus_ticks
@ src/game/reward.h:178:     if (!g->focus_ticks) return 0;
	cmp	r3, #0	@ _414,
	beq	.L489		@,
@ src/game/reward.h:179:     g->focus_ticks--;
	ldr	r3, [r0, #60]	@ _415, g_232(D)->focus_ticks
@ src/game/reward.h:179:     g->focus_ticks--;
	sub	r3, r3, #1	@ _416, _415,
	str	r3, [r0, #60]	@ _416, g_232(D)->focus_ticks
@ src/game/reward.h:180:     return (g->focus_ticks & 3u)==0;
	ldr	r3, [r0, #60]	@ _417, g_232(D)->focus_ticks
@ src/game/reward.h:180:     return (g->focus_ticks & 3u)==0;
	tst	r3, #3	@ _417,
	moveq	r0, #1	@ <retval>,
	movne	r0, #0	@ <retval>,
	b	.L485		@
.L737:
@ src/game/rules.c:271:         return (g->sea_clock&3u)==0 || old_mark==1 || g->phase!=SEAWATCH;
	ldr	r0, [r0, #4]	@ _89, g_232(D)->phase
@ src/game/rules.c:271:         return (g->sea_clock&3u)==0 || old_mark==1 || g->phase!=SEAWATCH;
	subs	r0, r0, #15	@ <retval>, _89,
	movne	r0, #1	@ <retval>,
	b	.L485		@
.L736:
@ src/game/rules.c:270:         if (g->sea_clock>=SEA_SESSION_TICKS) sea_finish_session(g);
	bl	sea_finish_session		@
	b	.L545		@
.L729:
@ src/game/rules.c:305:         if (g->finale_ticks) { g->phase=FINALE; return 1; }
	ldr	r3, [r0, #640]	@ i, g_232(D)->finale_ticks
@ src/game/rules.c:305:         if (g->finale_ticks) { g->phase=FINALE; return 1; }
	cmp	r3, #0	@ i,
@ src/game/rules.c:305:         if (g->finale_ticks) { g->phase=FINALE; return 1; }
	movne	r3, #20	@ tmp810,
	strne	r3, [r0, #4]	@ tmp810,
@ src/game/rules.c:305:         if (g->finale_ticks) { g->phase=FINALE; return 1; }
	bne	.L491		@,
@ src/game/campaign.h:230:     if(g->phase!=OVERWORLD) return 0;
	ldr	r2, [r0, #4]	@ _321, g_232(D)->phase
@ src/game/campaign.h:230:     if(g->phase!=OVERWORLD) return 0;
	cmp	r2, #7	@ _321,
	bne	.L489		@,
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	ldr	r2, [r0, #648]	@ _450, g_232(D)->finale_played
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	cmp	r2, #0	@ _450,
	bne	.L570		@,
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	ldr	r2, [r0, #124]	@ _451, g_232(D)->region
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	cmp	r2, #11	@ _451,
	beq	.L745		@,
.L570:
@ src/game/campaign.h:239:     g->world_ticks++;
	ldr	r2, [r0, #284]	@ _454, g_232(D)->world_ticks
@ src/game/campaign.h:239:     g->world_ticks++;
	add	r2, r2, #1	@ _455, _454,
	str	r2, [r0, #284]	@ _455, g_232(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r1, .L748+32	@ tmp816,
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r2, [r0, #284]	@ _456, g_232(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	and	r2, r2, r1	@ _457, _456, tmp816
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	cmp	r2, #128	@ _457,
	beq	.L571		@,
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r2, [r0, #284]	@ _458, g_232(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	and	r2, r2, r1	@ _459, _458, tmp816
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	cmp	r2, #224	@ _459,
	beq	.L571		@,
.L572:
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	ldr	r3, [r0, #288]	@ _460, g_232(D)->flush_ticks
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	cmp	r3, #0	@ _460,
	beq	.L577		@,
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	ldr	r3, [r0, #288]	@ _461, g_232(D)->flush_ticks
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	sub	r3, r3, #1	@ _462, _461,
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	cmp	r3, #0	@ _462,
	str	r3, [r0, #288]	@ _462, g_232(D)->flush_ticks
	beq	.L491		@,
.L577:
@ src/game/campaign.h:242:     return (g->world_ticks&7u)==0;
	ldr	r3, [r0, #284]	@ _463, g_232(D)->world_ticks
@ src/game/campaign.h:242:     return (g->world_ticks&7u)==0;
	tst	r3, #7	@ _463,
	moveq	r0, #1	@ <retval>,
	movne	r0, #0	@ <retval>,
	b	.L485		@
.L731:
@ src/game/rules.c:322:         g->focus_ticks++;
	ldr	r3, [r0, #60]	@ _169, g_232(D)->focus_ticks
@ src/game/rules.c:322:         g->focus_ticks++;
	add	r3, r3, #1	@ _170, _169,
	str	r3, [r0, #60]	@ _170, g_232(D)->focus_ticks
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	ldr	r3, [r0, #60]	@ _171, g_232(D)->focus_ticks
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	cmp	r3, #71	@ _171,
	bls	.L598		@,
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	ldr	r3, [r0, #32]	@ _172, g_232(D)->seen
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	ldr	r2, .L748+32	@ tmp836,
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	cmp	r3, r2	@ _172, tmp836
	movne	r3, #1	@ iftmp.40_205,
	moveq	r3, #2	@ iftmp.40_205,
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	str	r3, [r0, #4]	@ iftmp.40_205,
@ src/game/rules.c:323:         if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
	b	.L491		@
.L524:
@ src/game/rules.c:153:             g->flock[i].x=270*16;
	ldr	r2, .L748+36	@ tmp633,
	str	r2, [r3, #480]	@ tmp633, g_232(D)->flock[i_327].x
@ src/game/rules.c:154:             g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
	ldr	r2, [r3, #488]	@ _359, g_232(D)->flock[i_327].size
@ src/game/rules.c:154:             g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
	rsb	r2, r2, r2, lsl #3	@ _360, _359, _359,
	lsl	r2, r2, #1	@ tmp643, _360,
@ src/game/rules.c:154:             g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
	add	r2, r2, #20	@ _361, tmp643,
@ src/game/rules.c:154:             g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
	rsb	r2, r2, #0	@ _364, _361
@ src/game/rules.c:154:             g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
	str	r2, [r3, #492]	@ _364,
	b	.L518		@
.L598:
@ src/game/rules.c:324:         return g->focus_ticks%12==0;
	ldr	r2, [r0, #60]	@ _173, g_232(D)->focus_ticks
@ src/game/rules.c:324:         return g->focus_ticks%12==0;
	add	r3, r2, r2, lsl #2	@ tmp847, _173, _173,
	add	r3, r3, r3, lsl #4	@ tmp849, tmp847, tmp847,
	add	r3, r3, r3, lsl #8	@ tmp851, tmp849, tmp849,
	ldr	r1, .L748+40	@ tmp859,
	add	r3, r3, r3, lsl #16	@ tmp853, tmp851, tmp851,
	add	r2, r2, r3, lsl #1	@ tmp855, _173, tmp853,
	cmp	r1, r2, ror #2	@ tmp859, tmp855,
	movcs	r0, #1	@ <retval>,
	movcc	r0, #0	@ <retval>,
	b	.L485		@
.L579:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r3, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r1, [r0, #360]	@ _476, g_232(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r1, r1, #256	@ _477, _476,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r1, r1, #255	@ _478, _477,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r1, r1, #6	@ _479, _478,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r1, [r0, #360]	@ _479, g_232(D)->sound_event
.L582:
	add	r1, r0, r3, lsl #2	@ _480, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	lr, [r1, #664]	@ _481, MEM <volatile uint32_t> [(volatile struct GameState *)_480 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	lr, #0	@ _481,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L746		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L582		@,
	b	.L580		@
.L739:
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	ldr	lr, .L748+12	@ tmp530,
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	and	r1, r1, #15	@ _365, _344,
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	add	r1, lr, r1	@ tmp532, tmp530, _365
	ldrb	lr, [r1, #1628]	@ zero_extendqisi2	@ _377, night[_365]
@ src/game/rules.c:133:     if(day==3)return night[seed&15u];
	b	.L520		@
.L741:
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	ldr	r3, [r0, #100]	@ _484, g_232(D)->bird_x
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	cmp	r3, #48	@ _484,
	bgt	.L591		@,
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	ldr	r3, [r0, #116]	@ _485, g_232(D)->flight_dx
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	cmp	r3, #0	@ _485,
	blt	.L592		@,
.L591:
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	ldr	r3, [r0, #100]	@ _486, g_232(D)->bird_x
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	cmp	r3, #191	@ _486,
	ble	.L593		@,
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	ldr	r3, [r0, #116]	@ _487, g_232(D)->flight_dx
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	cmp	r3, #0	@ _487,
	ble	.L593		@,
.L592:
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	ldr	r3, [r0, #116]	@ _488, g_232(D)->flight_dx
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	rsb	r3, r3, #0	@ _489, _488
@ src/game/rules.c:87:     if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
	str	r3, [r0, #116]	@ _489, g_232(D)->flight_dx
.L593:
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	ldr	r3, [r0, #104]	@ _490, g_232(D)->bird_y
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	cmp	r3, #24	@ _490,
	bgt	.L594		@,
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	ldr	r3, [r0, #120]	@ _491, g_232(D)->flight_dy
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	cmp	r3, #0	@ _491,
	blt	.L595		@,
.L594:
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	ldr	r3, [r0, #104]	@ _492, g_232(D)->bird_y
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	cmp	r3, #81	@ _492,
	ble	.L596		@,
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	ldr	r3, [r0, #120]	@ _493, g_232(D)->flight_dy
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	cmp	r3, #0	@ _493,
	ble	.L596		@,
.L595:
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	ldr	r3, [r0, #120]	@ _494, g_232(D)->flight_dy
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	rsb	r3, r3, #0	@ _495, _494
@ src/game/rules.c:88:     if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
	str	r3, [r0, #120]	@ _495, g_232(D)->flight_dy
.L596:
@ src/game/rules.c:89:     g->bird_x+=g->flight_dx;
	ldr	r3, [r0, #116]	@ _496, g_232(D)->flight_dx
@ src/game/rules.c:89:     g->bird_x+=g->flight_dx;
	ldr	r2, [r0, #100]	@ _497, g_232(D)->bird_x
@ src/game/rules.c:89:     g->bird_x+=g->flight_dx;
	add	r3, r3, r2	@ _498, _496, _497
	str	r3, [r0, #100]	@ _498, g_232(D)->bird_x
@ src/game/rules.c:90:     g->bird_y+=g->flight_dy;
	ldr	r3, [r0, #120]	@ _499, g_232(D)->flight_dy
@ src/game/rules.c:90:     g->bird_y+=g->flight_dy;
	ldr	r2, [r0, #104]	@ _500, g_232(D)->bird_y
@ src/game/rules.c:90:     g->bird_y+=g->flight_dy;
	add	r3, r3, r2	@ _501, _499, _500
	str	r3, [r0, #104]	@ _501, g_232(D)->bird_y
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	ldr	r3, [r0, #4]	@ _502, g_232(D)->phase
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	cmp	r3, #4	@ _502,
	bne	.L597		@,
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	ldr	r3, [r0, #116]	@ _503, g_232(D)->flight_dx
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	ldr	r2, [r0, #108]	@ _504, g_232(D)->camera_x
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	add	r3, r3, r2	@ _505, _503, _504
	str	r3, [r0, #108]	@ _505, g_232(D)->camera_x
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	ldr	r3, [r0, #120]	@ _506, g_232(D)->flight_dy
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	ldr	r2, [r0, #112]	@ _507, g_232(D)->camera_y
@ src/game/rules.c:91:     if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
	add	r3, r3, r2	@ _508, _506, _507
	str	r3, [r0, #112]	@ _508, g_232(D)->camera_y
.L597:
@ src/game/rules.c:317:             if(g->phase==FRAMING) {move_camera(g,held);return 1;}
	ldr	r3, [r0, #4]	@ _166, g_232(D)->phase
@ src/game/rules.c:317:             if(g->phase==FRAMING) {move_camera(g,held);return 1;}
	cmp	r3, #6	@ _166,
	bne	.L590		@,
@ src/game/rules.c:317:             if(g->phase==FRAMING) {move_camera(g,held);return 1;}
	bl	move_camera		@
@ src/game/rules.c:317:             if(g->phase==FRAMING) {move_camera(g,held);return 1;}
	b	.L491		@
.L740:
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	and	lr, r1, #63	@ _368, _344,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	cmp	lr, #63	@ _368,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	moveq	lr, #35	@ _377,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	ldrne	lr, .L748+12	@ tmp534,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	andne	r1, r1, #15	@ _369, _344,
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	addne	r1, lr, r1	@ tmp536, tmp534, _369
@ src/game/rules.c:134:     if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
	ldrbne	lr, [r1, #1644]	@ zero_extendqisi2	@ _377, offshore[_369]
	b	.L520		@
.L571:
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _468, g_232(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _469, _468,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _470, _469,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #6	@ _471, _470,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _471, g_232(D)->sound_event
.L574:
	add	r2, r0, r3, lsl #2	@ _196, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _473, MEM <volatile uint32_t> [(volatile struct GameState *)_196 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _473,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L747		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L574		@,
	b	.L572		@
.L744:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _335, g_232(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _335, MEM <volatile uint32_t> [(volatile struct GameState *)_33 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L503		@
.L745:
@ src/game/campaign.h:235:         (g->cleared_mask&(1u<<(REGION_COUNT-1)))) {
	ldr	r2, [r0, #204]	@ _452, g_232(D)->cleared_mask
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	tst	r2, #2048	@ _452,
	beq	.L570		@,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r1, #1	@ tmp812,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r2, #260	@ tmp813,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r3, #20	@ tmp814,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r1, [r0, #648]	@ tmp812, g_232(D)->finale_played
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r2, [r0, #640]	@ tmp813, g_232(D)->finale_ticks
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r3, [r0, #4]	@ tmp814,
@ src/game/campaign.h:237:         return 1;
	b	.L491		@
.L746:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _482, g_232(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r1, #664]	@ _482, MEM <volatile uint32_t> [(volatile struct GameState *)_480 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L580		@
.L743:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _448, g_232(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _448, MEM <volatile uint32_t> [(volatile struct GameState *)_375 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L555		@
.L747:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _474, g_232(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _474, MEM <volatile uint32_t> [(volatile struct GameState *)_196 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L572		@
.L749:
	.align	2
.L748:
	.word	99999
	.word	1664525
	.word	1013904223
	.word	.LANCHOR0
	.word	1321528399
	.word	-480
	.word	715827882
	.word	2116
	.word	511
	.word	4320
	.word	357913941
	.size	rules_tick, .-rules_tick
	.align	2
	.global	world_perch_x
	.syntax unified
	.arm
	.type	world_perch_x, %function
world_perch_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	ldr	r3, .L751	@ tmp119,
	add	r0, r0, r0, lsl #1	@ tmp122, tmp126, tmp126,
	add	r0, r0, r1	@ tmp123, tmp122, tmp127
	add	r3, r3, r0, lsl #1	@ tmp124, tmp119, tmp123,
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	ldrb	r0, [r3, #320]	@ zero_extendqisi2	@, perches[map_3(D)][habitat_4(D)][0]
	bx	lr	@
.L752:
	.align	2
.L751:
	.word	.LANCHOR0
	.size	world_perch_x, .-world_perch_x
	.align	2
	.global	world_perch_y
	.syntax unified
	.arm
	.type	world_perch_y, %function
world_perch_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:32: unsigned world_perch_y(unsigned map,unsigned habitat) { return perches[map][habitat][1]; }
	ldr	r3, .L754	@ tmp119,
	add	r0, r0, r0, lsl #1	@ tmp122, tmp126, tmp126,
	add	r0, r0, r1	@ tmp123, tmp122, tmp127
	add	r3, r3, r0, lsl #1	@ tmp124, tmp119, tmp123,
@ src/game/campaign_rules_data.h:32: unsigned world_perch_y(unsigned map,unsigned habitat) { return perches[map][habitat][1]; }
	ldrb	r0, [r3, #321]	@ zero_extendqisi2	@, perches[map_3(D)][habitat_4(D)][1]
	bx	lr	@
.L755:
	.align	2
.L754:
	.word	.LANCHOR0
	.size	world_perch_y, .-world_perch_y
	.align	2
	.global	world_exit_x
	.syntax unified
	.arm
	.type	world_exit_x, %function
world_exit_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:33: unsigned world_exit_x(unsigned map) { (void)map; return 14; }
	mov	r0, #14	@,
	bx	lr	@
	.size	world_exit_x, .-world_exit_x
	.align	2
	.global	world_exit_y
	.syntax unified
	.arm
	.type	world_exit_y, %function
world_exit_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:34: unsigned world_exit_y(unsigned map) { return province_map[map].post_y; }
	ldr	r3, .L758	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
@ src/game/campaign_rules_data.h:34: unsigned world_exit_y(unsigned map) { return province_map[map].post_y; }
	ldrb	r0, [r3, #149]	@ zero_extendqisi2	@, province_map[map_3(D)].post_y
	bx	lr	@
.L759:
	.align	2
.L758:
	.word	.LANCHOR0
	.size	world_exit_y, .-world_exit_y
	.align	2
	.global	world_west_y
	.syntax unified
	.arm
	.type	world_west_y, %function
world_west_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:38:     if (map<1 || map>=SEA_MAP) return 0;
	sub	r3, r0, #1	@ _1, map,
@ src/game/campaign_rules_data.h:38:     if (map<1 || map>=SEA_MAP) return 0;
	cmp	r3, #10	@ _1,
@ src/game/campaign_rules_data.h:37: unsigned world_west_y(unsigned map) {
	mov	r2, r0	@ map, tmp140
@ src/game/campaign_rules_data.h:38:     if (map<1 || map>=SEA_MAP) return 0;
	bhi	.L763		@,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	mov	r0, #1	@ <retval>,
	ldr	r3, .L765	@ tmp126,
	rsb	r2, r2, r2, lsl #3	@ _15, map, map,
	add	r3, r3, r2, lsl r0	@ _14, tmp126, _15,
	sub	r3, r3, #2	@ ivtmp.567, _14,
.L762:
@ src/game/campaign_rules_data.h:40:         if (province_map[map].trail[y-1] & 2u) return y;
	ldrh	r2, [r3, #2]!	@ MEM[(short unsigned int *)_19], MEM[(short unsigned int *)_19]
	tst	r2, #2	@ MEM[(short unsigned int *)_19],
	bxne	lr	@
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	add	r0, r0, #1	@ <retval>, <retval>,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	cmp	r0, #6	@ <retval>,
	bne	.L762		@,
@ src/game/campaign_rules_data.h:41:     return 1;
	mov	r0, #1	@ <retval>,
	bx	lr	@
.L763:
@ src/game/campaign_rules_data.h:38:     if (map<1 || map>=SEA_MAP) return 0;
	mov	r0, #0	@ <retval>,
@ src/game/campaign_rules_data.h:42: }
	bx	lr	@
.L766:
	.align	2
.L765:
	.word	.LANCHOR0+136
	.size	world_west_y, .-world_west_y
	.align	2
	.global	world_walkable
	.syntax unified
	.arm
	.type	world_walkable, %function
world_walkable:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:45:     if(map>SEA_MAP) return 0;
	cmp	r0, #12	@ map,
	bhi	.L773		@,
@ src/game/campaign_rules_data.h:46:     if(x==world_exit_x(map)) return y==world_exit_y(map);
	cmp	r1, #14	@ x,
	beq	.L776		@,
@ src/game/campaign_rules_data.h:47:     if(x==0 && map>=1 && map<SEA_MAP) return y==world_west_y(map);
	cmp	r0, #0	@ map,
	cmpne	r0, #12	@, map,
	movne	r3, #1	@ tmp157,
	moveq	r3, #0	@ tmp157,
	cmp	r1, #0	@ x,
	movne	r3, #0	@, tmp163
	andeq	r3, r3, #1	@,, tmp163, tmp157
	cmp	r3, #0	@ tmp163,
	bne	.L777		@,
@ src/game/campaign_rules_data.h:48:     return x <= 13 && y >= 1 && y <= 5 &&
	sub	r2, r2, #1	@ _24, y,
@ src/game/campaign_rules_data.h:48:     return x <= 13 && y >= 1 && y <= 5 &&
	cmp	r1, #13	@ x,
	cmpls	r2, #4	@, _24,
	bls	.L778		@,
.L773:
@ src/game/campaign_rules_data.h:45:     if(map>SEA_MAP) return 0;
	mov	r0, #0	@ <retval>,
	bx	lr	@
.L777:
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	mov	r3, #1	@ y,
	ldr	r1, .L779	@ tmp165,
	rsb	r0, r0, r0, lsl #3	@ _4, map, map,
	add	r1, r1, r0, lsl r3	@ _7, tmp165, _4,
	sub	r1, r1, #2	@ ivtmp.580, _7,
.L772:
@ src/game/campaign_rules_data.h:40:         if (province_map[map].trail[y-1] & 2u) return y;
	ldrh	r0, [r1, #2]!	@ MEM[(short unsigned int *)_41], MEM[(short unsigned int *)_41]
	tst	r0, #2	@ MEM[(short unsigned int *)_41],
	bne	.L771		@,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	add	r3, r3, #1	@ y, y,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	cmp	r3, #6	@ y,
	bne	.L772		@,
@ src/game/campaign_rules_data.h:41:     return 1;
	mov	r3, #1	@ y,
.L771:
@ src/game/campaign_rules_data.h:47:     if(x==0 && map>=1 && map<SEA_MAP) return y==world_west_y(map);
	sub	r3, r2, r3	@, y, y
	rsbs	r0, r3, #0	@ <retval>,,
	adc	r0, r0, r3	@ <retval>, <retval>,
@ src/game/campaign_rules_data.h:47:     if(x==0 && map>=1 && map<SEA_MAP) return y==world_west_y(map);
	bx	lr	@
.L778:
@ src/game/campaign_rules_data.h:49:            (province_map[map].trail[y-1] & (1u << x)) != 0;
	rsb	r0, r0, r0, lsl #3	@ tmp189, map, map,
	ldr	r3, .L779+4	@ tmp186,
	add	r2, r0, r2	@ tmp190, tmp189, _24
	add	r3, r3, r2, lsl #1	@ tmp192, tmp186, tmp190,
	ldrh	r0, [r3, #136]	@ _11, province_map[map_15(D)].trail[_24]
@ src/game/campaign_rules_data.h:49:            (province_map[map].trail[y-1] & (1u << x)) != 0;
	lsr	r0, r0, r1	@ _12, _11, x
	and	r0, r0, #1	@ <retval>, _12,
	bx	lr	@
.L776:
@ src/game/campaign_rules_data.h:34: unsigned world_exit_y(unsigned map) { return province_map[map].post_y; }
	ldr	r3, .L779+4	@ tmp143,
	rsb	r0, r0, r0, lsl #3	@ tmp146, map, map,
	add	r3, r3, r0, lsl #1	@ tmp148, tmp143, tmp146,
	ldrb	r0, [r3, #149]	@ zero_extendqisi2	@ _21, province_map[map_15(D)].post_y
@ src/game/campaign_rules_data.h:46:     if(x==world_exit_x(map)) return y==world_exit_y(map);
	sub	r2, r0, r2	@, _21, y
	rsbs	r0, r2, #0	@ <retval>,,
	adc	r0, r0, r2	@ <retval>, <retval>,
@ src/game/campaign_rules_data.h:46:     if(x==world_exit_x(map)) return y==world_exit_y(map);
	bx	lr	@
.L780:
	.align	2
.L779:
	.word	.LANCHOR0+136
	.word	.LANCHOR0
	.size	world_walkable, .-world_walkable
	.align	2
	.global	world_guide_x
	.syntax unified
	.arm
	.type	world_guide_x, %function
world_guide_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	r3, .L782	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldrb	r0, [r3, #146]	@ zero_extendqisi2	@, province_map[map_3(D)].guide_x
	bx	lr	@
.L783:
	.align	2
.L782:
	.word	.LANCHOR0
	.size	world_guide_x, .-world_guide_x
	.align	2
	.global	world_guide_y
	.syntax unified
	.arm
	.type	world_guide_y, %function
world_guide_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldr	r3, .L785	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldrb	r0, [r3, #147]	@ zero_extendqisi2	@, province_map[map_3(D)].guide_y
	bx	lr	@
.L786:
	.align	2
.L785:
	.word	.LANCHOR0
	.size	world_guide_y, .-world_guide_y
	.align	2
	.global	world_post_x
	.syntax unified
	.arm
	.type	world_post_x, %function
world_post_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:53: unsigned world_post_x(unsigned map) { return province_map[map].post_x; }
	ldr	r3, .L788	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
@ src/game/campaign_rules_data.h:53: unsigned world_post_x(unsigned map) { return province_map[map].post_x; }
	ldrb	r0, [r3, #148]	@ zero_extendqisi2	@, province_map[map_3(D)].post_x
	bx	lr	@
.L789:
	.align	2
.L788:
	.word	.LANCHOR0
	.size	world_post_x, .-world_post_x
	.align	2
	.global	world_post_y
	.syntax unified
	.arm
	.type	world_post_y, %function
world_post_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
	ldr	r3, .L791	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
	ldrb	r0, [r3, #149]	@ zero_extendqisi2	@, province_map[map_1(D)].post_y
	bx	lr	@
.L792:
	.align	2
.L791:
	.word	.LANCHOR0
	.size	world_post_y, .-world_post_y
	.align	2
	.global	world_spawn_x
	.syntax unified
	.arm
	.type	world_spawn_x, %function
world_spawn_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	r3, .L794	@ tmp119,
	rsb	r0, r0, r0, lsl #3	@ tmp122, tmp127, tmp127,
	add	r3, r3, r0, lsl #1	@ tmp124, tmp119, tmp122,
	ldrb	r0, [r3, #146]	@ zero_extendqisi2	@ _5, province_map[map_2(D)].guide_x
@ src/game/campaign_rules_data.h:55: unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
	sub	r0, r0, #1	@, _5,
	bx	lr	@
.L795:
	.align	2
.L794:
	.word	.LANCHOR0
	.size	world_spawn_x, .-world_spawn_x
	.align	2
	.global	world_spawn_y
	.syntax unified
	.arm
	.type	world_spawn_y, %function
world_spawn_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
	ldr	r3, .L797	@ tmp118,
	rsb	r0, r0, r0, lsl #3	@ tmp121, tmp125, tmp125,
	add	r3, r3, r0, lsl #1	@ tmp123, tmp118, tmp121,
	ldrb	r0, [r3, #147]	@ zero_extendqisi2	@, province_map[map_1(D)].guide_y
	bx	lr	@
.L798:
	.align	2
.L797:
	.word	.LANCHOR0
	.size	world_spawn_y, .-world_spawn_y
	.align	2
	.global	world_dock_x
	.syntax unified
	.arm
	.type	world_dock_x, %function
world_dock_x:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:58: unsigned world_dock_x(unsigned map) { (void)map; return 9; }
	mov	r0, #9	@,
	bx	lr	@
	.size	world_dock_x, .-world_dock_x
	.align	2
	.global	world_dock_y
	.syntax unified
	.arm
	.type	world_dock_y, %function
world_dock_y:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:59: unsigned world_dock_y(unsigned map) { (void)map; return 1; }
	mov	r0, #1	@,
	bx	lr	@
	.size	world_dock_y, .-world_dock_y
	.align	2
	.global	campaign_goal
	.syntax unified
	.arm
	.type	campaign_goal, %function
campaign_goal:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:61: unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
	ldr	r3, .L802	@ tmp122,
	umull	r2, r3, r0, r3	@ tmp132, tmp121, map, tmp121
	bic	r2, r3, #1	@ tmp124, tmp121,
	add	r2, r2, r3, lsr #1	@ tmp125, tmp124, tmp121,
	sub	r0, r0, r2	@ _1, map, tmp125
@ src/game/campaign_rules_data.h:61: unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
	add	r0, r0, r3, lsr #2	@ _3, _1, tmp121,
@ src/game/campaign_rules_data.h:61: unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
	add	r0, r0, #3	@, _3,
	bx	lr	@
.L803:
	.align	2
.L802:
	.word	-1431655765
	.size	campaign_goal, .-campaign_goal
	.align	2
	.global	campaign_boss_slot
	.syntax unified
	.arm
	.type	campaign_boss_slot, %function
campaign_boss_slot:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldr	r3, .L807	@ tmp121,
	umull	r2, r3, r0, r3	@ tmp146, tmp120, map, tmp120
	bic	r2, r3, #1	@ tmp123, tmp120,
	add	r2, r2, r3, lsr #1	@ tmp124, tmp123, tmp120,
	sub	r0, r0, r2	@ tmp125, map, tmp124
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	r0, #2	@ tmp125,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldreq	r2, .L807+4	@ tmp139,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	lsr	r3, r3, #1	@ tmp119, tmp120,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	addeq	r3, r2, r3	@ tmp143, tmp139, tmp119
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r0, [r3, #1608]	@ zero_extendqisi2	@ <retval>, subjects[_2]
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r0, #9	@ <retval>,
@ src/game/campaign_rules_data.h:65: }
	bx	lr	@
.L808:
	.align	2
.L807:
	.word	-1431655765
	.word	.LANCHOR0
	.size	campaign_boss_slot, .-campaign_boss_slot
	.align	2
	.global	campaign_boss_target
	.syntax unified
	.arm
	.type	campaign_boss_target, %function
campaign_boss_target:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	r3, [r0, #8]	@ _1, g_8(D)->habitat
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	r2, .L812	@ tmp131,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	ip, [r0, #12]	@ _3, g_8(D)->selection
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	r1, [r0, #124]	@ _5, g_8(D)->region
	umull	r0, r2, r1, r2	@ tmp158, tmp130, _5, tmp130
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	r3, r3, r3, lsl #1	@ _2, _1, _1,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	bic	r0, r2, #1	@ tmp133, tmp130,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	r3, r3, ip	@ _4, _2, _3
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	lsr	ip, r2, #1	@ tmp129, tmp130,
	add	r2, r0, r2, lsr #1	@ tmp134, tmp133, tmp130,
	sub	r1, r1, r2	@ tmp135, _5, tmp134
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	r1, #2	@ tmp135,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r0, #9	@ iftmp.51_13,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldreq	r2, .L812+4	@ tmp149,
	addeq	r2, r2, ip	@ tmp153, tmp149, tmp129
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r0, [r2, #1608]	@ zero_extendqisi2	@ iftmp.51_13, subjects[_11]
@ src/game/campaign_rules_data.h:68: }
	sub	r3, r3, r0	@, _4, iftmp.51_13
	rsbs	r0, r3, #0	@,,
	adc	r0, r0, r3	@,,
	bx	lr	@
.L813:
	.align	2
.L812:
	.word	-1431655765
	.word	.LANCHOR0
	.size	campaign_boss_target, .-campaign_boss_target
	.align	2
	.global	campaign_badge_name
	.syntax unified
	.arm
	.type	campaign_badge_name, %function
campaign_badge_name:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:90: const char *campaign_badge_name(unsigned id) { return badge_text[id][0]; }
	ldr	r3, .L815	@ tmp117,
	add	r3, r3, r0, lsl #3	@ tmp118, tmp117, tmp121,
@ src/game/campaign_rules_data.h:90: const char *campaign_badge_name(unsigned id) { return badge_text[id][0]; }
	ldr	r0, [r3, #1692]	@, badge_text[id_2(D)][0]
	bx	lr	@
.L816:
	.align	2
.L815:
	.word	.LANCHOR0
	.size	campaign_badge_name, .-campaign_badge_name
	.align	2
	.global	campaign_badge_goal
	.syntax unified
	.arm
	.type	campaign_badge_goal, %function
campaign_badge_goal:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign_rules_data.h:91: const char *campaign_badge_goal(unsigned id) { return badge_text[id][1]; }
	ldr	r3, .L818	@ tmp117,
	add	r3, r3, r0, lsl #3	@ tmp118, tmp117, tmp121,
@ src/game/campaign_rules_data.h:91: const char *campaign_badge_goal(unsigned id) { return badge_text[id][1]; }
	ldr	r0, [r3, #1696]	@, badge_text[id_2(D)][1]
	bx	lr	@
.L819:
	.align	2
.L818:
	.word	.LANCHOR0
	.size	campaign_badge_goal, .-campaign_badge_goal
	.align	2
	.global	campaign_cost
	.syntax unified
	.arm
	.type	campaign_cost, %function
campaign_cost:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:30:     if (g->assist) return 0;
	ldr	r3, [r0, #240]	@ _1, g_4(D)->assist
@ src/game/campaign.h:30:     if (g->assist) return 0;
	cmp	r3, #0	@ _1,
	bne	.L824		@,
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	r2, [r0, #124]	@ _9, g_4(D)->region
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	ldr	r3, .L831	@ tmp130,
	umull	ip, r3, r2, r3	@ tmp141, tmp129, _9, tmp129
@ src/game/campaign.h:29: unsigned campaign_cost(const volatile GameState *g, unsigned base) {
	str	lr, [sp, #-4]!	@,
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	lr, [r0, #52]	@ _11, g_4(D)->location
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	ldr	ip, [r0, #8]	@ _12, g_4(D)->habitat
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	cmp	lr, ip	@ _11, _12
@ src/game/campaign.h:31:     unsigned district = g->region / 3;
	lsr	r3, r3, #1	@ district, tmp129,
@ src/game/campaign.h:32:     if (g->location != g->habitat) {
	beq	.L822		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r3, #1	@ district,
	beq	.L826		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r2, #2	@ _9,
	bhi	.L823		@,
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	ldr	r3, [r0, #244]	@ _13, g_4(D)->tide_pass
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	cmp	r3, #0	@ _13,
	beq	.L823		@,
.L826:
@ src/game/campaign.h:33:         if (district == 1 || (district == 0 && g->tide_pass)) return base;
	mov	r0, r1	@ <retval>, base
@ src/game/campaign.h:39: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L822:
@ src/game/campaign.h:36:     unsigned alert = g->alert;
	ldr	r2, [r0, #56]	@ alert, g_4(D)->alert
@ src/game/campaign.h:37:     if (district == 2 && alert) alert--;
	sub	r0, r3, #2	@, _7,
	rsbs	r3, r0, #0	@ _7,,
	adc	r3, r3, r0	@ _7, _7,
	cmp	r2, #0	@ alert,
	moveq	r3, #0	@ _7,
@ src/game/campaign.h:38:     return base + alert;
	add	r0, r1, r2	@ _22, base, alert
	sub	r0, r0, r3	@ <retval>, _22, _7
@ src/game/campaign.h:39: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L823:
@ src/game/campaign.h:34:         return base + 1;
	add	r0, r1, #1	@ <retval>, base,
@ src/game/campaign.h:39: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L824:
@ src/game/campaign.h:30:     if (g->assist) return 0;
	mov	r0, #0	@ <retval>,
@ src/game/campaign.h:39: }
	bx	lr	@
.L832:
	.align	2
.L831:
	.word	-1431655765
	.size	campaign_cost, .-campaign_cost
	.align	2
	.global	campaign_focus_width
	.syntax unified
	.arm
	.type	campaign_focus_width, %function
campaign_focus_width:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	push	{r4, r5, lr}	@
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	r2, .L839	@ tmp137,
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	r4, [r0, #124]	@ _1, g_11(D)->region
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	ldr	r3, [r0, #124]	@ _3, g_11(D)->region
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	umull	ip, r4, r2, r4	@ tmp179, tmp136, tmp137, tmp136
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	ip, [r0, #8]	@ _16, g_11(D)->habitat
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	lr, [r0, #12]	@ _18, g_11(D)->selection
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	ip, ip, ip, lsl #1	@ _17, _16, _16,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	lr, ip, lr	@ _19, _17, _18
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	ip, [r0, #124]	@ _20, g_11(D)->region
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	umull	r0, r5, r2, r3	@ tmp180, tmp139, tmp137, _3
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	umull	r0, r2, ip, r2	@ tmp181, tmp149, _20, tmp149
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	bic	r0, r5, #1	@ tmp142, tmp139,
	add	r0, r0, r5, lsr #1	@ tmp143, tmp142, tmp139,
	sub	r3, r3, r0	@ _4, _3, tmp143
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	bic	r0, r2, #1	@ tmp152, tmp149,
	add	r0, r0, r2, lsr #1	@ tmp153, tmp152, tmp149,
	sub	ip, ip, r0	@ tmp154, _20, tmp153
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	ip, #2	@ tmp154,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r2, #9	@ iftmp.51_24,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldreq	r0, .L839+4	@ tmp168,
	lsreq	r2, r2, #1	@ tmp148, tmp149,
	addeq	r2, r0, r2	@ tmp172, tmp168, tmp148
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r2, [r2, #1608]	@ zero_extendqisi2	@ iftmp.51_24, subjects[_22]
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	add	r3, r3, r4, lsr #1	@ _5, _4, tmp136,
@ src/game/campaign.h:42:     unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
	cmp	lr, r2	@ _19, iftmp.51_24
	addeq	r3, r3, #1	@,, deduction, _5
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	add	r2, r3, #3	@ _8, deduction,
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	cmp	r2, r1	@ _8, width
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	movcs	r0, #3	@ <retval>,
@ src/game/campaign.h:43:     return width > deduction + 3 ? width - deduction : 3;
	subcc	r0, r1, r3	@ <retval>, width, deduction
@ src/game/campaign.h:44: }
	pop	{r4, r5, lr}	@
	bx	lr	@
.L840:
	.align	2
.L839:
	.word	-1431655765
	.word	.LANCHOR0
	.size	campaign_focus_width, .-campaign_focus_width
	.align	2
	.global	campaign_follow_time
	.syntax unified
	.arm
	.type	campaign_follow_time, %function
campaign_follow_time:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:47:     unsigned district = g->region / 3;
	ldr	r2, [r0, #124]	@ _1, g_8(D)->region
@ src/game/campaign.h:46: unsigned campaign_follow_time(const volatile GameState *g) {
	str	lr, [sp, #-4]!	@,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	r1, [r0, #8]	@ _12, g_8(D)->habitat
@ src/game/campaign.h:47:     unsigned district = g->region / 3;
	ldr	r3, .L848	@ tmp130,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	lr, [r0, #12]	@ _14, g_8(D)->selection
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	ldr	ip, [r0, #124]	@ _16, g_8(D)->region
@ src/game/campaign.h:47:     unsigned district = g->region / 3;
	umull	r0, r2, r3, r2	@ tmp163, tmp129, tmp130, tmp129
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	umull	r0, r3, ip, r3	@ tmp164, tmp135, _16, tmp135
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	r1, r1, r1, lsl #1	@ _13, _12, _12,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	add	r1, r1, lr	@ _15, _13, _14
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	bic	lr, r3, #1	@ tmp138, tmp135,
	add	lr, lr, r3, lsr #1	@ tmp139, tmp138, tmp135,
@ src/game/campaign.h:47:     unsigned district = g->region / 3;
	lsr	r2, r2, #1	@ district, tmp129,
@ src/game/campaign.h:48:     unsigned steps = FOLLOW_STEPS + (district == 3 ? 16 : 0);
	cmp	r2, #3	@ district,
@ src/game/campaign_rules_data.h:67:     return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
	sub	ip, ip, lr	@ tmp140, _16, tmp139
@ src/game/campaign.h:48:     unsigned steps = FOLLOW_STEPS + (district == 3 ? 16 : 0);
	moveq	r0, #100	@ <retval>,
	movne	r0, #84	@ <retval>,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	ip, #2	@ tmp140,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r3, #9	@ iftmp.51_20,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldreq	ip, .L848+4	@ tmp154,
	lsreq	r3, r3, #1	@ tmp134, tmp135,
	addeq	r3, ip, r3	@ tmp158, tmp154, tmp134
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r3, [r3, #1608]	@ zero_extendqisi2	@ iftmp.51_20, subjects[_18]
@ src/game/campaign.h:49:     if (campaign_boss_target(g)) steps -= 12 + 4 * district;
	cmp	r1, r3	@ _15, iftmp.51_20
@ src/game/campaign.h:49:     if (campaign_boss_target(g)) steps -= 12 + 4 * district;
	addeq	r2, r2, #3	@ _3, district,
@ src/game/campaign.h:49:     if (campaign_boss_target(g)) steps -= 12 + 4 * district;
	subeq	r0, r0, r2, lsl #2	@ <retval>, <retval>, _3,
@ src/game/campaign.h:51: }
	ldr	lr, [sp], #4	@,
	bx	lr	@
.L849:
	.align	2
.L848:
	.word	-1431655765
	.word	.LANCHOR0
	.size	campaign_follow_time, .-campaign_follow_time
	.align	2
	.global	campaign_penalty
	.syntax unified
	.arm
	.type	campaign_penalty, %function
campaign_penalty:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign.h:54:     if (g->assist) return 0;
	ldr	r2, [r0, #240]	@ _1, g_8(D)->assist
@ src/game/campaign.h:54:     if (g->assist) return 0;
	cmp	r2, #0	@ _1,
	bne	.L851		@,
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	ldr	r3, [r0, #124]	@ _2, g_8(D)->region
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	sub	r3, r3, #9	@ _10, _2,
	cmp	r3, #2	@ _10,
	bhi	.L854		@,
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	ldr	r3, [r0, #252]	@ _4, g_8(D)->flight_guard
@ src/game/campaign.h:55:     if (g->region / 3 == 3 && g->flight_guard) {
	cmp	r3, #0	@ _4,
	bne	.L855		@,
.L854:
@ src/game/campaign.h:59:     return 1;
	mov	r0, #1	@ <retval>,
@ src/game/campaign.h:60: }
	bx	lr	@
.L855:
@ src/game/campaign.h:56:         g->flight_guard = 0;
	str	r2, [r0, #252]	@ _1, g_8(D)->flight_guard
.L851:
@ src/game/campaign.h:54:     if (g->assist) return 0;
	mov	r0, #0	@ <retval>,
	bx	lr	@
	.size	campaign_penalty, .-campaign_penalty
	.align	2
	.global	guide_subject
	.syntax unified
	.arm
	.type	guide_subject, %function
guide_subject:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	ldr	r3, .L857	@ tmp119,
	add	r3, r3, r0, lsl #1	@ tmp121, tmp119, tmp124,
	add	r3, r3, r1	@ tmp122, tmp121, tmp125
@ src/game/guide_rules.h:11: }
	ldrb	r0, [r3, #1456]	@ zero_extendqisi2	@, subjects[province_3(D)][reply_4(D)]
	bx	lr	@
.L858:
	.align	2
.L857:
	.word	.LANCHOR0
	.size	guide_subject, .-guide_subject
	.align	2
	.global	world_perch_slot
	.syntax unified
	.arm
	.type	world_perch_slot, %function
world_perch_slot:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	ldr	r3, [r0, #216]	@ map, g_31(D)->map_book
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	ldr	r2, [r0, #284]	@ _1, g_31(D)->world_ticks
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	ldr	ip, .L889	@ tmp152,
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	add	r2, r3, r2, lsr #9	@ _3, map, _1,
@ src/game/campaign.h:206: unsigned world_perch_slot(const volatile GameState *g,unsigned habitat) {
	push	{r4, r5, r6, r7, r8, r9, r10, lr}	@
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	umull	lr, ip, r2, ip	@ tmp237, tmp151, _3, tmp151
@ src/game/campaign.h:208:     unsigned same_trip=g->trip_region==map;
	ldr	lr, [r0, #212]	@ _4, g_31(D)->trip_region
@ src/game/campaign.h:209:     unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
	cmp	lr, r3	@ _4, map
@ src/game/campaign.h:209:     unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
	movne	r8, #0	@ iftmp.54_45,
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	bic	lr, ip, #1	@ tmp154, tmp151,
@ src/game/campaign.h:209:     unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
	ldreq	r8, [r0, #24]	@ iftmp.54_45, g_31(D)->time
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	add	ip, lr, ip, lsr #1	@ tmp155, tmp154, tmp151,
@ src/game/campaign.h:209:     unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
	ldreq	r5, [r0, #32]	@ iftmp.55_27, g_31(D)->seen
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	ldr	lr, [r0, #296]	@ _5, g_31(D)->encounter
@ src/game/campaign.h:207:     unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
	sub	r2, r2, ip	@ ivtmp.645, _3, tmp155
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	add	ip, r1, #1	@ _6, habitat,
@ src/game/campaign.h:209:     unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
	movne	r5, r8	@ iftmp.55_27, iftmp.54_45
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	cmp	lr, ip	@ _5, _6
	beq	.L861		@,
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	ldr	ip, [r0, #288]	@ _7, g_31(D)->flush_ticks
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	cmp	ip, #0	@ _7,
	bne	.L861		@,
.L887:
	ldr	r4, .L889+4	@ tmp233,
	lsl	lr, r3, #3	@ tmp234, map,
.L862:
@ src/game/campaign.h:216:     unsigned fallback=habitat*3;
	add	r1, r1, r1, lsl #1	@ fallback, habitat, habitat,
	mov	r0, r1	@ <retval>, fallback
@ src/game/species_data.h:64:     return visits[region][slot];
	add	lr, lr, r3	@ tmp207, tmp234, map
@ src/game/campaign.h:218:         unsigned slot=habitat*3+(start+i)%3;
	ldr	r6, .L889	@ tmp191,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	lr, r4, lr	@ tmp208, tmp233, tmp207
	add	r7, r2, #3	@ _57, ivtmp.645,
.L867:
@ src/game/campaign.h:218:         unsigned slot=habitat*3+(start+i)%3;
	umull	r3, ip, r6, r2	@ tmp239, tmp190, tmp191, ivtmp.645
	bic	r3, ip, #1	@ tmp193, tmp190,
	add	r3, r3, ip, lsr #1	@ tmp194, tmp193, tmp190,
	sub	r3, r2, r3	@ _18, ivtmp.645, tmp194
@ src/game/campaign.h:218:         unsigned slot=habitat*3+(start+i)%3;
	add	r3, r3, r1	@ slot, _18, fallback
@ src/game/species_data.h:64:     return visits[region][slot];
	add	ip, lr, r3	@ tmp209, tmp208, slot
	ldrb	ip, [ip, #1336]	@ zero_extendqisi2	@ _44, visits[map_32][slot_41]
@ src/game/campaign.h:222:         if(b->cost==3 && b->preferred!=time) continue;
	add	r9, ip, ip, lsl #1	@ tmp231, _44, _44,
@ src/game/campaign.h:220:         if(species_is_guest(id))continue;
	cmp	ip, #0	@ _44,
@ src/game/campaign.h:217:     for(unsigned i=0;i<3;i++) {
	add	r2, r2, #1	@ ivtmp.645, ivtmp.645,
@ src/game/campaign.h:222:         if(b->cost==3 && b->preferred!=time) continue;
	add	r9, r4, r9, lsl #3	@ tmp217, tmp233, tmp231,
@ src/game/campaign.h:223:         if(!(seen&(1u<<slot))) return slot;
	lsr	r10, r5, r3	@ _21, iftmp.55_27, slot
@ src/game/campaign.h:220:         if(species_is_guest(id))continue;
	beq	.L865		@,
@ src/game/campaign.h:222:         if(b->cost==3 && b->preferred!=time) continue;
	ldr	ip, [r9, #412]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].cost, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].cost
	cmp	ip, #3	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].cost,
	beq	.L888		@,
.L866:
@ src/game/campaign.h:223:         if(!(seen&(1u<<slot))) return slot;
	tst	r10, #1	@ _21,
@ src/game/campaign.h:223:         if(!(seen&(1u<<slot))) return slot;
	mov	r0, r3	@ <retval>, slot
@ src/game/campaign.h:223:         if(!(seen&(1u<<slot))) return slot;
	beq	.L859		@,
.L865:
@ src/game/campaign.h:217:     for(unsigned i=0;i<3;i++) {
	cmp	r7, r2	@ _57, ivtmp.645
	bne	.L867		@,
.L859:
@ src/game/campaign.h:227: }
	pop	{r4, r5, r6, r7, r8, r9, r10, lr}	@
	bx	lr	@
.L861:
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	ldr	ip, [r0, #292]	@ _8, g_31(D)->wild_slot
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	cmp	ip, #8	@ _8,
	bhi	.L887		@,
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	ldr	ip, [r0, #292]	@ _9, g_31(D)->wild_slot
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	ldr	lr, .L889	@ tmp159,
	umull	r4, ip, lr, ip	@ tmp238, tmp158, tmp159, tmp158
@ src/game/campaign.h:210:     if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
	cmp	r1, ip, lsr #1	@ habitat, tmp158,
	bne	.L887		@,
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	ldr	ip, [r0, #292]	@ _11, g_31(D)->wild_slot
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	lsr	ip, r5, ip	@ _12, iftmp.55_27, _11
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	tst	ip, #1	@ _12,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r4, .L889+4	@ tmp233,
	lslne	lr, r3, #3	@ tmp234, map,
@ src/game/campaign.h:211:        g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
	bne	.L862		@,
@ src/game/campaign.h:212:         unsigned saved=region_species(map,g->wild_slot);
	ldr	lr, [r0, #292]	@ _14, g_31(D)->wild_slot
@ src/game/species_data.h:64:     return visits[region][slot];
	add	ip, r3, r3, lsl #3	@ tmp165, map, map,
	add	ip, r4, ip	@ tmp166, tmp233, tmp165
	add	ip, ip, lr	@ tmp167, tmp166, _14
	ldrb	ip, [ip, #1336]	@ zero_extendqisi2	@ _37, visits[map_32][_14]
@ src/game/campaign.h:213:         if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
	cmp	ip, #0	@ _37,
@ src/game/species_data.h:64:     return visits[region][slot];
	lsl	lr, r3, #3	@ tmp234, map,
@ src/game/campaign.h:213:         if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
	beq	.L862		@,
@ src/game/campaign.h:213:         if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
	add	ip, ip, ip, lsl #1	@ tmp232, _37, _37,
	add	ip, r4, ip, lsl #3	@ tmp175, tmp233, tmp232,
@ src/game/campaign.h:213:         if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
	ldr	r6, [ip, #412]	@ birds[_37].cost, birds[_37].cost
	cmp	r6, #3	@ birds[_37].cost,
	bne	.L863		@,
@ src/game/campaign.h:213:         if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
	ldr	ip, [ip, #420]	@ birds[_37].preferred, birds[_37].preferred
	cmp	ip, r8	@ birds[_37].preferred, iftmp.54_45
	bne	.L862		@,
.L863:
@ src/game/campaign.h:214:             return g->wild_slot;
	ldr	r0, [r0, #292]	@ <retval>, g_31(D)->wild_slot
	b	.L859		@
.L888:
@ src/game/campaign.h:222:         if(b->cost==3 && b->preferred!=time) continue;
	ldr	ip, [r9, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].preferred
	cmp	ip, r8	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_44].preferred, iftmp.54_45
	beq	.L866		@,
	b	.L865		@
.L890:
	.align	2
.L889:
	.word	-1431655765
	.word	.LANCHOR0
	.size	world_perch_slot, .-world_perch_slot
	.align	2
	.global	world_tick
	.syntax unified
	.arm
	.type	world_tick, %function
world_tick:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
	@ link register save eliminated.
@ src/game/campaign.h:230:     if(g->phase!=OVERWORLD) return 0;
	ldr	r3, [r0, #4]	@ _1, g_5(D)->phase
@ src/game/campaign.h:230:     if(g->phase!=OVERWORLD) return 0;
	cmp	r3, #7	@ _1,
	bne	.L902		@,
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	ldr	r3, [r0, #648]	@ _8, g_5(D)->finale_played
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	cmp	r3, #0	@ _8,
	beq	.L910		@,
.L893:
@ src/game/campaign.h:239:     g->world_ticks++;
	ldr	r3, [r0, #284]	@ _12, g_5(D)->world_ticks
@ src/game/campaign.h:239:     g->world_ticks++;
	add	r3, r3, #1	@ _13, _12,
	str	r3, [r0, #284]	@ _13, g_5(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r2, .L912	@ tmp147,
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r3, [r0, #284]	@ _14, g_5(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	and	r3, r3, r2	@ _15, _14, tmp147
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	cmp	r3, #128	@ _15,
	beq	.L895		@,
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	ldr	r3, [r0, #284]	@ _16, g_5(D)->world_ticks
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	and	r3, r3, r2	@ _17, _16, tmp147
@ src/game/campaign.h:240:     if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
	cmp	r3, #224	@ _17,
	beq	.L895		@,
.L898:
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	ldr	r3, [r0, #288]	@ _18, g_5(D)->flush_ticks
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	cmp	r3, #0	@ _18,
	beq	.L901		@,
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	ldr	r3, [r0, #288]	@ _19, g_5(D)->flush_ticks
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	sub	r3, r3, #1	@ _20, _19,
@ src/game/campaign.h:241:     if(g->flush_ticks && --g->flush_ticks==0) return 1;
	cmp	r3, #0	@ _20,
	str	r3, [r0, #288]	@ _20, g_5(D)->flush_ticks
	beq	.L894		@,
.L901:
@ src/game/campaign.h:242:     return (g->world_ticks&7u)==0;
	ldr	r3, [r0, #284]	@ _21, g_5(D)->world_ticks
@ src/game/campaign.h:242:     return (g->world_ticks&7u)==0;
	tst	r3, #7	@ _21,
	moveq	r0, #1	@ <retval>,
	movne	r0, #0	@ <retval>,
	bx	lr	@
.L902:
@ src/game/campaign.h:230:     if(g->phase!=OVERWORLD) return 0;
	mov	r0, #0	@ <retval>,
@ src/game/campaign.h:243: }
	bx	lr	@
.L910:
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	ldr	r3, [r0, #124]	@ _9, g_5(D)->region
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	cmp	r3, #11	@ _9,
	bne	.L893		@,
@ src/game/campaign.h:235:         (g->cleared_mask&(1u<<(REGION_COUNT-1)))) {
	ldr	r3, [r0, #204]	@ _10, g_5(D)->cleared_mask
@ src/game/campaign.h:234:     if (!g->finale_played && g->region==REGION_COUNT-1 &&
	tst	r3, #2048	@ _10,
	beq	.L893		@,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r1, #1	@ tmp143,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r2, #260	@ tmp144,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	mov	r3, #20	@ tmp145,
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r1, [r0, #648]	@ tmp143, g_5(D)->finale_played
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r2, [r0, #640]	@ tmp144, g_5(D)->finale_ticks
@ src/game/campaign.h:236:         g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
	str	r3, [r0, #4]	@ tmp145, g_5(D)->phase
.L894:
@ src/game/campaign.h:237:         return 1;
	mov	r0, #1	@ <retval>,
	bx	lr	@
.L895:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r3, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [r0, #360]	@ _26, g_5(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _27, _26,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _28, _27,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #6	@ _29, _28,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [r0, #360]	@ _29, g_5(D)->sound_event
.L899:
	add	r2, r0, r3, lsl #2	@ _25, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _31, MEM <volatile uint32_t> [(volatile struct GameState *)_25 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _31,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L911		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L899		@,
	b	.L898		@
.L911:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [r0, #360]	@ _32, g_5(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _32, MEM <volatile uint32_t> [(volatile struct GameState *)_25 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L898		@
.L913:
	.align	2
.L912:
	.word	511
	.size	world_tick, .-world_tick
	.align	2
	.global	world_observe_here
	.syntax unified
	.arm
	.type	world_observe_here, %function
world_observe_here:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	ldr	r3, [r0, #296]	@ _1, g_28(D)->encounter
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	cmp	r3, #0	@ _1,
@ src/game/campaign.h:255: int world_observe_here(const volatile GameState *g) {
	push	{r4, r5, r6, lr}	@
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	beq	.L917		@,
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	ldr	r3, [r0, #296]	@ _2, g_28(D)->encounter
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	cmp	r3, #3	@ _2,
	mov	r4, r0	@ g, tmp174
	bhi	.L917		@,
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	ldr	r3, [r0, #216]	@ _3, g_28(D)->map_book
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	cmp	r3, #11	@ _3,
	bhi	.L917		@,
@ src/game/campaign.h:257:     unsigned h=g->encounter-1;
	ldr	r6, [r0, #296]	@ _4, g_28(D)->encounter
@ src/game/campaign.h:257:     unsigned h=g->encounter-1;
	sub	r6, r6, #1	@ h, _4,
@ src/game/campaign.h:258:     if(!aimed_at_perch(g,h))return 0;
	mov	r1, r6	@, h
	bl	aimed_at_perch		@
@ src/game/campaign.h:258:     if(!aimed_at_perch(g,h))return 0;
	subs	r5, r0, #0	@ <retval>, tmp175
	bne	.L931		@,
.L917:
@ src/game/campaign.h:256:     if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
	mov	r5, #0	@ <retval>,
.L914:
@ src/game/campaign.h:266: }
	mov	r0, r5	@, <retval>
	pop	{r4, r5, r6, lr}	@
	bx	lr	@
.L931:
@ src/game/campaign.h:259:     unsigned slot=world_perch_slot(g,h);
	mov	r1, r6	@, h
	mov	r0, r4	@, g
	bl	world_perch_slot		@
@ src/game/campaign.h:260:     if(g->trip_region!=g->map_book)return 1;
	ldr	r2, [r4, #212]	@ _6, g_28(D)->trip_region
@ src/game/campaign.h:260:     if(g->trip_region!=g->map_book)return 1;
	ldr	r3, [r4, #216]	@ _7, g_28(D)->map_book
@ src/game/campaign.h:260:     if(g->trip_region!=g->map_book)return 1;
	cmp	r2, r3	@ _6, _7
	bne	.L914		@,
@ src/game/campaign.h:261:     if(g->seen&(1u<<slot))return -1;
	mov	r3, #1	@ tmp147,
@ src/game/campaign.h:261:     if(g->seen&(1u<<slot))return -1;
	ldr	ip, [r4, #32]	@ _8, g_28(D)->seen
@ src/game/campaign.h:261:     if(g->seen&(1u<<slot))return -1;
	ands	ip, ip, r3, lsl r0	@, _10, _8, tmp147,
	bne	.L923		@,
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	ldr	r3, [r4, #216]	@ _11, g_28(D)->map_book
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	ldr	r2, .L932	@ tmp165,
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	ldr	lr, [r4, #216]	@ _12, g_28(D)->map_book
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	umull	r1, r2, lr, r2	@ tmp177, tmp164, _12, tmp164
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	ldr	r1, .L932+4	@ tmp148,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp152, _11, _11,
	add	r3, r1, r3	@ tmp153, tmp148, tmp152
	add	r3, r3, r0	@ tmp154, tmp153, slot
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _39, visits[_11][slot_32]
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	add	r3, r3, r3, lsl #1	@ tmp160, _39, _39,
	add	r1, r1, r3, lsl #3	@ tmp162, tmp148, tmp160,
	ldr	r3, [r1, #412]	@ fee, birds[_39].cost
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	ldr	r1, [r4, #52]	@ _13, g_28(D)->location
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	cmp	r1, r6	@ _13, h
@ src/game/campaign.h:262:     unsigned fee=birds[region_species(g->map_book,slot)].cost,d=g->map_book/3;
	lsr	r2, r2, #1	@ d, tmp164,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	beq	.L918		@,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	cmp	r2, #1	@ d,
	beq	.L921		@,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	cmp	lr, #2	@ _12,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	addhi	r3, r3, #1	@ fee, fee,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	bhi	.L921		@,
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	ldr	r2, [r4, #244]	@ _14, g_28(D)->tide_pass
@ src/game/campaign.h:263:     if(g->location!=h)fee+=d!=1 && !(d==0 && g->tide_pass);
	cmp	r2, #0	@ _14,
	addeq	r3, r3, #1	@,, fee, fee
.L921:
@ src/game/campaign.h:265:     return !g->assist && fee>g->energy?-2:1;
	ldr	r2, [r4, #240]	@ _19, g_28(D)->assist
@ src/game/campaign.h:265:     return !g->assist && fee>g->energy?-2:1;
	cmp	r2, #0	@ _19,
	bne	.L914		@,
@ src/game/campaign.h:265:     return !g->assist && fee>g->energy?-2:1;
	ldr	r5, [r4, #16]	@ _20, g_28(D)->energy
@ src/game/campaign.h:265:     return !g->assist && fee>g->energy?-2:1;
	cmp	r5, r3	@ _20, fee
	movcs	r5, #0	@ _41,
	mvncc	r5, #0	@ _41,
	eor	r5, r5, #1	@ <retval>, _41,
	b	.L914		@
.L918:
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	cmp	r2, #2	@ d,
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	ldr	r2, [r4, #56]	@ _16, g_28(D)->alert
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	bne	.L922		@,
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	ldr	ip, [r4, #56]	@ _17, g_28(D)->alert
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	subs	ip, ip, #0	@ _10, _17,
	movne	ip, #1	@ _10,
.L922:
	add	r3, r2, r3	@ _48, _16, fee
@ src/game/campaign.h:264:     else fee+=g->alert-(d==2 && g->alert);
	sub	r3, r3, ip	@ fee, _48, _10
	b	.L921		@
.L923:
@ src/game/campaign.h:261:     if(g->seen&(1u<<slot))return -1;
	mvn	r5, #0	@ <retval>,
	b	.L914		@
.L933:
	.align	2
.L932:
	.word	-1431655765
	.word	.LANCHOR0
	.size	world_observe_here, .-world_observe_here
	.align	2
	.syntax unified
	.arm
	.type	map_input, %function
map_input:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/campaign.h:286:     if (keys & KEY_START) {
	tst	r1, #8	@ keys,
@ src/game/campaign.h:284: static int map_input(volatile GameState *g, unsigned keys) {
	push	{r4, r5, r6, r7, r8, lr}	@
@ src/game/campaign.h:284: static int map_input(volatile GameState *g, unsigned keys) {
	mov	r4, r0	@ g, tmp466
@ src/game/campaign.h:285:     unsigned map = g->map_book;
	ldr	r5, [r0, #216]	@ map, g_42(D)->map_book
@ src/game/campaign.h:286:     if (keys & KEY_START) {
	bne	.L989		@,
@ src/game/campaign.h:291:     if (keys & KEY_B) {
	tst	r1, #2	@ keys,
	bne	.L990		@,
@ src/game/campaign.h:296:     if (keys & KEY_A) {
	ands	r6, r1, #1	@ h, keys,
	beq	.L939		@,
@ src/game/campaign.h:297:         if(map==REGION_COUNT-1 && (g->cleared_mask&(1u<<map)) &&
	cmp	r5, #11	@ map,
	beq	.L991		@,
.L940:
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	r6, .L998	@ tmp255,
	rsb	r3, r5, r5, lsl #3	@ tmp258, map, map,
	add	r6, r6, r3, lsl #1	@ tmp260, tmp255, tmp258,
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	r1, [r6, #147]	@ zero_extendqisi2	@ y.64_114, province_map[map_43].guide_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r3, [r4, #132]	@ _108, MEM[(const volatile struct GameState *)g_42(D)].map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r4, #136]	@ _112, MEM[(const volatile struct GameState *)g_42(D)].map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, r1	@ dy, _112, y.64_114
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r2	@ _117, dy
	mul	r1, r2, r1	@ _117, dy, _117
	mov	r2, r1	@ _117, _117
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	r1, [r6, #146]	@ zero_extendqisi2	@ x.63_110, province_map[map_43].guide_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r3, r3, r1	@ dx, _108, x.63_110
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r3	@ _118, dx
	mla	r1, r3, r1, r2	@ _118, dx, _118, _117
@ src/game/campaign.h:301:         if (beside(g,world_guide_x(map),world_guide_y(map))) {
	cmp	r1, #1	@ _118,
	ble	.L992		@,
@ src/game/campaign.h:308:         int approach=world_observe_here(g);
	mov	r0, r4	@, g
	bl	world_observe_here		@
@ src/game/campaign.h:309:         if(approach<0)return 1;
	cmp	r0, #0	@ approach
	blt	.L936		@,
@ src/game/campaign.h:310:         if (!approach && map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
	eor	r3, r0, #1	@ _25, approach,
@ src/game/campaign.h:310:         if (!approach && map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
	cmp	r5, #2	@ map,
	movhi	r3, #0	@, tmp287
	andls	r3, r3, #1	@,, tmp287, _25
	cmp	r3, #0	@ tmp287,
	beq	.L944		@,
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r3, [r4, #132]	@ _121, MEM[(const volatile struct GameState *)g_42(D)].map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	r2, [r6, #148]	@ zero_extendqisi2	@ x.63_123, province_map[map_43].post_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldrb	r1, [r6, #149]	@ zero_extendqisi2	@ y.64_127, province_map[map_43].post_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r3, r3, r2	@ dx, _121, x.63_123
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r4, #136]	@ _125, MEM[(const volatile struct GameState *)g_42(D)].map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, r1	@ dy, _125, y.64_127
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r2	@ _130, dy
	mul	r1, r2, r1	@ _130, dy, _130
	mov	r2, r1	@ _130, _130
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r3	@ _131, dx
	mla	r1, r3, r1, r2	@ _131, dx, _131, _130
@ src/game/campaign.h:310:         if (!approach && map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
	cmp	r1, #1	@ _131,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r3, r1	@ _131, _131
@ src/game/campaign.h:311:             g->tide_pass = 1;
	movle	r3, #1	@ tmp307,
	strle	r3, [r4, #244]	@ tmp307, g_42(D)->tide_pass
@ src/game/campaign.h:310:         if (!approach && map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
	ble	.L936		@,
.L944:
@ src/game/campaign.h:314:         if (!approach && map == 0 && beside(g,world_dock_x(map),world_dock_y(map))) {
	orrs	r3, r5, r0	@ tmp474, map, approach
	beq	.L993		@,
@ src/game/campaign.h:318:         if(map!=SEA_MAP && approach) {
	cmp	r5, #12	@ map,
	moveq	r0, #0	@, tmp320
	andne	r0, r0, #1	@,, tmp320, approach
	cmp	r0, #0	@ tmp320,
	beq	.L946		@,
@ src/game/campaign.h:319:             unsigned slot=world_perch_slot(g,g->encounter-1);
	ldr	r1, [r4, #296]	@ _12, g_42(D)->encounter
@ src/game/campaign.h:319:             unsigned slot=world_perch_slot(g,g->encounter-1);
	mov	r0, r4	@, g
	sub	r1, r1, #1	@, _12,
	bl	world_perch_slot		@
@ src/game/campaign.h:320:             g->wild_slot=slot;
	str	r0, [r4, #292]	@ slot, g_42(D)->wild_slot
@ src/game/campaign.h:321:             g->region=map;
	str	r5, [r4, #124]	@ map, g_42(D)->region
@ src/game/campaign.h:322:             if(g->trip_region!=map) start_trip(g);
	ldr	r3, [r4, #212]	@ _14, g_42(D)->trip_region
@ src/game/campaign.h:322:             if(g->trip_region!=map) start_trip(g);
	cmp	r3, r5	@ _14, map
@ src/game/campaign.h:319:             unsigned slot=world_perch_slot(g,g->encounter-1);
	mov	r6, r0	@ slot, tmp469
@ src/game/campaign.h:322:             if(g->trip_region!=map) start_trip(g);
@ src/game/campaign.h:322:             if(g->trip_region!=map) start_trip(g);
	movne	r0, r4	@, g
	blne	start_trip		@
.L947:
@ src/game/campaign.h:326:             g->phase=PLAY;
	mov	r2, #1	@ tmp330,
@ src/game/campaign.h:325:             g->message=MSG_READY;
	mov	r1, #0	@ tmp329,
@ src/game/campaign.h:323:             g->start_habitat=g->habitat=slot/3;
	ldr	r3, .L998+4	@ tmp323,
	umull	r0, r3, r6, r3	@ tmp475, tmp322, slot, tmp322
	lsr	r3, r3, r2	@ _15, tmp322,
@ src/game/campaign.h:323:             g->start_habitat=g->habitat=slot/3;
	str	r3, [r4, #8]	@ _15, g_42(D)->habitat
@ src/game/campaign.h:323:             g->start_habitat=g->habitat=slot/3;
	str	r3, [r4, #304]	@ _15, g_42(D)->start_habitat
@ src/game/campaign.h:324:             g->selection=slot%3;
	add	r3, r3, r3, lsl r2	@ tmp328, _15, _15,
	sub	r6, r6, r3	@ _16, slot, tmp328
@ src/game/campaign.h:324:             g->selection=slot%3;
	str	r6, [r4, #12]	@ _16, g_42(D)->selection
@ src/game/campaign.h:325:             g->message=MSG_READY;
	str	r1, [r4, #40]	@ tmp329, g_42(D)->message
@ src/game/campaign.h:326:             g->phase=PLAY;
	str	r2, [r4, #4]	@ tmp330, g_42(D)->phase
@ src/game/campaign.h:329:             return 1;
	b	.L936		@
.L990:
@ src/game/campaign.h:293:         g->phase = ROUTES;
	mov	r3, #10	@ tmp249,
@ src/game/campaign.h:292:         g->route_cursor = map;
	str	r5, [r0, #220]	@ map, g_42(D)->route_cursor
@ src/game/campaign.h:293:         g->phase = ROUTES;
	str	r3, [r0, #4]	@ tmp249,
.L936:
@ src/game/campaign.h:289:         return 1;
	mov	r0, #1	@ <retval>,
.L934:
@ src/game/campaign.h:362: }
	pop	{r4, r5, r6, r7, r8, lr}	@
	bx	lr	@
.L989:
@ src/game/campaign.h:287:         g->cheat_step = 0;
	mov	r2, #0	@ tmp246,
@ src/game/campaign.h:288:         g->phase = ACHIEVEMENTS;
	mov	r3, #9	@ tmp247,
@ src/game/campaign.h:287:         g->cheat_step = 0;
	str	r2, [r0, #236]	@ tmp246, g_42(D)->cheat_step
@ src/game/campaign.h:288:         g->phase = ACHIEVEMENTS;
	str	r3, [r0, #4]	@ tmp247,
@ src/game/campaign.h:289:         return 1;
	b	.L936		@
.L939:
@ src/game/campaign.h:338:     if (keys & KEY_LEFT) { g->facing = 1; x--; }
	tst	r1, #32	@ keys,
@ src/game/campaign.h:337:     unsigned x = g->map_x, y = g->map_y;
	ldr	r7, [r0, #132]	@ x, g_42(D)->map_x
@ src/game/campaign.h:337:     unsigned x = g->map_x, y = g->map_y;
	ldr	r8, [r0, #136]	@ y, g_42(D)->map_y
@ src/game/campaign.h:338:     if (keys & KEY_LEFT) { g->facing = 1; x--; }
	bne	.L994		@,
@ src/game/campaign.h:339:     else if (keys & KEY_RIGHT) { g->facing = 2; x++; }
	tst	r1, #16	@ keys,
	beq	.L950		@,
@ src/game/campaign.h:339:     else if (keys & KEY_RIGHT) { g->facing = 2; x++; }
	mov	r3, #2	@ tmp336,
	str	r3, [r0, #140]	@ tmp336,
@ src/game/campaign.h:339:     else if (keys & KEY_RIGHT) { g->facing = 2; x++; }
	add	r7, r7, #1	@ x, x,
.L949:
@ src/game/campaign.h:343:     if (world_walkable(map,x,y)) {
	mov	r2, r8	@, y
	mov	r1, r7	@, x
	mov	r0, r5	@, map
	bl	world_walkable		@
@ src/game/campaign.h:343:     if (world_walkable(map,x,y)) {
	cmp	r0, #0	@ tmp470,
	beq	.L936		@,
@ src/game/campaign.h:346:         if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
	rsbs	r3, r7, #1	@ tmp348, x,
	movcc	r3, #0	@ tmp348,
	cmp	r5, #0	@ map,
@ src/game/campaign.h:345:         g->notice=MAP_NOTICE_NONE;
	mov	r2, #0	@ tmp341,
@ src/game/campaign.h:346:         if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
	moveq	r3, #0	@ tmp348,
	cmp	r3, r2	@ tmp348,
@ src/game/campaign.h:344:         g->map_x=x; g->map_y=y;
	str	r7, [r4, #132]	@ x, g_42(D)->map_x
@ src/game/campaign.h:344:         g->map_x=x; g->map_y=y;
	str	r8, [r4, #136]	@ y, g_42(D)->map_y
@ src/game/campaign.h:345:         g->notice=MAP_NOTICE_NONE;
	str	r2, [r4, #300]	@ tmp341, g_42(D)->notice
@ src/game/campaign.h:346:         if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
	beq	.L953		@,
@ src/game/campaign.h:346:         if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
	cmp	r5, #11	@ map,
	bhi	.L954		@,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	mov	r3, #1	@ y,
	ldr	r2, .L998+8	@ tmp350,
	rsb	r1, r5, r5, lsl #3	@ _39, map, map,
	add	r2, r2, r1, lsl r3	@ _196, tmp350, _39,
	sub	r2, r2, #2	@ ivtmp.676, _196,
.L956:
@ src/game/campaign_rules_data.h:40:         if (province_map[map].trail[y-1] & 2u) return y;
	ldrh	r1, [r2, #2]!	@ MEM[(short unsigned int *)_178], MEM[(short unsigned int *)_178]
	tst	r1, #2	@ MEM[(short unsigned int *)_178],
	bne	.L955		@,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	add	r3, r3, #1	@ y, y,
@ src/game/campaign_rules_data.h:39:     for (unsigned y=1;y<=5;y++)
	cmp	r3, #6	@ y,
	bne	.L956		@,
@ src/game/campaign_rules_data.h:41:     return 1;
	mov	r3, #1	@ y,
.L955:
@ src/game/campaign.h:346:         if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
	cmp	r8, r3	@ y, y
	bne	.L954		@,
@ src/game/campaign_rules_data.h:38:     if (map<1 || map>=SEA_MAP) return 0;
	sub	r5, r5, #1	@ _143, map,
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	r2, .L998	@ tmp364,
	rsb	r1, r5, r5, lsl #3	@ tmp367, _143, _143,
	add	r2, r2, r1, lsl #1	@ tmp369, tmp364, tmp367,
@ src/game/campaign.h:347:             g->encounter=g->flush_ticks=0;
	mov	r3, #0	@ tmp362,
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldrb	r1, [r2, #146]	@ zero_extendqisi2	@ _167, province_map[_143].guide_x
@ src/game/campaign.h:9:     g->facing = 2;
	mov	r0, #2	@ tmp379,
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldrb	ip, [r2, #147]	@ zero_extendqisi2	@ _170, province_map[_143].guide_y
@ src/game/campaign_rules_data.h:55: unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
	sub	r2, r1, #1	@ _168, _167,
@ src/game/campaign.h:348:             map_arrival(g,map-1);g->notice=MAP_NOTICE_ARRIVAL;
	mov	r1, #3	@ tmp386,
@ src/game/campaign.h:347:             g->encounter=g->flush_ticks=0;
	str	r3, [r4, #288]	@ tmp362, g_42(D)->flush_ticks
@ src/game/campaign.h:347:             g->encounter=g->flush_ticks=0;
	str	r3, [r4, #296]	@ tmp362, g_42(D)->encounter
@ src/game/campaign.h:5:     g->region = map;
	str	r5, [r4, #124]	@ _143, g_42(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	r5, [r4, #216]	@ _143, g_42(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r2, [r4, #132]	@ _168, g_42(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	ip, [r4, #136]	@ _170, g_42(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r0, [r4, #140]	@ tmp379, g_42(D)->facing
.L988:
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #296]	@ tmp348,
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #288]	@ tmp348,
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #284]	@ tmp348,
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [r4, #304]	@ tmp348,
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [r4, #292]	@ tmp348,
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r3, [r4, #300]	@ tmp348,
@ src/game/campaign.h:352:             if(map==SEA_MAP) {map_arrival(g,0);g->notice=MAP_NOTICE_ARRIVAL;}
	str	r1, [r4, #300]	@ tmp408,
	b	.L936		@
.L994:
@ src/game/campaign.h:338:     if (keys & KEY_LEFT) { g->facing = 1; x--; }
	mov	r3, #1	@ tmp334,
@ src/game/campaign.h:338:     if (keys & KEY_LEFT) { g->facing = 1; x--; }
	sub	r7, r7, #1	@ x, x,
@ src/game/campaign.h:338:     if (keys & KEY_LEFT) { g->facing = 1; x--; }
	str	r3, [r0, #140]	@ tmp334,
	b	.L949		@
.L992:
@ src/game/campaign.h:303:             g->guide_step = g->reply = g->branch = 0;
	mov	r3, #0	@ tmp274,
@ src/game/campaign.h:304:             if (map==SEA_MAP) g->sea_route=0;
	cmp	r5, #12	@ map,
@ src/game/campaign.h:302:             g->region = map;
	str	r5, [r4, #124]	@ map, g_42(D)->region
@ src/game/campaign.h:303:             g->guide_step = g->reply = g->branch = 0;
	str	r3, [r4, #340]	@ tmp274, g_42(D)->branch
@ src/game/campaign.h:303:             g->guide_step = g->reply = g->branch = 0;
	str	r3, [r4, #336]	@ tmp274, g_42(D)->reply
@ src/game/campaign.h:303:             g->guide_step = g->reply = g->branch = 0;
	str	r3, [r4, #332]	@ tmp274, g_42(D)->guide_step
@ src/game/campaign.h:304:             if (map==SEA_MAP) g->sea_route=0;
	streq	r3, [r4, #468]	@ tmp274, g_42(D)->sea_route
@ src/game/campaign.h:305:             g->phase = NPC_DIALOG;
	mov	r3, #8	@ tmp278,
	str	r3, [r4, #4]	@ tmp278,
@ src/game/campaign.h:306:             return 1;
	b	.L936		@
.L991:
@ src/game/campaign.h:297:         if(map==REGION_COUNT-1 && (g->cleared_mask&(1u<<map)) &&
	ldr	r3, [r0, #204]	@ _4, g_42(D)->cleared_mask
@ src/game/campaign.h:297:         if(map==REGION_COUNT-1 && (g->cleared_mask&(1u<<map)) &&
	tst	r3, #2048	@ _4,
	beq	.L940		@,
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r0, #132]	@ _64, MEM[(const volatile struct GameState *)g_42(D)].map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, #14	@ dx, _64,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r2	@ _77, dx
	mul	r1, r2, r1	@ _77, dx, _77
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r3, [r0, #136]	@ _84, MEM[(const volatile struct GameState *)g_42(D)].map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r3, r3, #4	@ dy, _84,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r2, r1	@ _77, _77
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r3	@ _74, dy
	mla	r1, r3, r1, r2	@ _74, dy, _74, _77
@ src/game/campaign.h:297:         if(map==REGION_COUNT-1 && (g->cleared_mask&(1u<<map)) &&
	cmp	r1, #1	@ _74,
	bgt	.L940		@,
	b	.L987		@
.L953:
@ src/game/campaign.h:350:         else if(x==world_exit_x(map) && y==world_exit_y(map)) {
	cmp	r7, #14	@ x,
	beq	.L995		@,
.L954:
@ src/game/campaign.h:268:     if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
	ldr	r3, [r4, #216]	@ _176, g_42(D)->map_book
@ src/game/campaign.h:268:     if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
	cmp	r3, #12	@ _176,
@ src/game/campaign.h:268:     if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
	moveq	r3, #0	@ tmp439,
	streq	r3, [r4, #288]	@ tmp439, g_42(D)->flush_ticks
@ src/game/campaign.h:268:     if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
	streq	r3, [r4, #296]	@ tmp439,
@ src/game/campaign.h:268:     if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
	beq	.L936		@,
@ src/game/campaign.h:269:     unsigned closest=2, habitat=3;
	mov	r5, #3	@ habitat,
@ src/game/campaign.h:269:     unsigned closest=2, habitat=3;
	mov	r2, #2	@ closest,
	ldr	r1, .L998	@ tmp463,
.L961:
@ src/game/campaign.h:271:         int dx=(int)g->map_x-(int)world_perch_x(g->map_book,h);
	ldr	r0, [r4, #132]	@ _244, g_42(D)->map_x
@ src/game/campaign.h:271:         int dx=(int)g->map_x-(int)world_perch_x(g->map_book,h);
	ldr	r3, [r4, #216]	@ _246, g_42(D)->map_book
@ src/game/campaign_rules_data.h:31: unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
	add	r3, r3, r3, lsl #1	@ tmp444, _246, _246,
	add	r3, r3, r6	@ tmp445, tmp444, h
	add	r3, r1, r3, lsl #1	@ tmp446, tmp463, tmp445,
@ src/game/campaign.h:271:         int dx=(int)g->map_x-(int)world_perch_x(g->map_book,h);
	ldrb	r3, [r3, #320]	@ zero_extendqisi2	@ _248, perches[_246][h_240][0]
@ src/game/campaign.h:272:         int dy=(int)g->map_y-(int)world_perch_y(g->map_book,h);
	ldr	ip, [r4, #136]	@ _250, g_42(D)->map_y
@ src/game/campaign.h:271:         int dx=(int)g->map_x-(int)world_perch_x(g->map_book,h);
	sub	r0, r0, r3	@ dx, _244, _248
@ src/game/campaign.h:272:         int dy=(int)g->map_y-(int)world_perch_y(g->map_book,h);
	ldr	r3, [r4, #216]	@ _252, g_42(D)->map_book
@ src/game/campaign_rules_data.h:32: unsigned world_perch_y(unsigned map,unsigned habitat) { return perches[map][habitat][1]; }
	add	r3, r3, r3, lsl #1	@ tmp452, _252, _252,
	add	r3, r3, r6	@ tmp453, tmp452, h
	add	r3, r1, r3, lsl #1	@ tmp454, tmp463, tmp453,
@ src/game/campaign.h:272:         int dy=(int)g->map_y-(int)world_perch_y(g->map_book,h);
	ldrb	r3, [r3, #321]	@ zero_extendqisi2	@ _254, perches[_252][h_240][1]
@ src/game/campaign.h:272:         int dy=(int)g->map_y-(int)world_perch_y(g->map_book,h);
	sub	r3, ip, r3	@ dy, _250, _254
@ src/game/campaign.h:273:         unsigned dist=(unsigned)(dx*dx+dy*dy);
	mov	ip, r3	@ _257, dy
	mul	ip, r3, ip	@ _257, dy, _257
	mov	r3, ip	@ _257, _257
@ src/game/campaign.h:273:         unsigned dist=(unsigned)(dx*dx+dy*dy);
	mla	r3, r0, r0, r3	@ dist, dx, dx, dist
@ src/game/campaign.h:274:         if(dist<closest){closest=dist;habitat=h;}
	cmp	r2, r3	@ closest, dist
	movhi	r5, r6	@ habitat, h
@ src/game/campaign.h:270:     for(unsigned h=0;h<3;h++) {
	add	r6, r6, #1	@ h, h,
@ src/game/campaign.h:274:         if(dist<closest){closest=dist;habitat=h;}
	movhi	r2, r3	@ closest, dist
@ src/game/campaign.h:270:     for(unsigned h=0;h<3;h++) {
	cmp	r6, #3	@ h,
	bne	.L961		@,
@ src/game/campaign.h:276:     if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
	cmp	r5, #3	@ habitat,
	beq	.L964		@,
@ src/game/campaign.h:276:     if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
	mov	r1, r5	@, habitat
	mov	r0, r4	@, g
	bl	aimed_at_perch		@
@ src/game/campaign.h:276:     if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
	cmp	r0, #0	@ tmp471,
	beq	.L964		@,
@ src/game/campaign.h:277:     if(g->encounter==habitat+1) return;
	ldr	r3, [r4, #296]	@ _198, g_42(D)->encounter
@ src/game/campaign.h:277:     if(g->encounter==habitat+1) return;
	add	r6, r5, #1	@ _199, habitat,
@ src/game/campaign.h:277:     if(g->encounter==habitat+1) return;
	cmp	r3, r6	@ _198, _199
	beq	.L936		@,
@ src/game/campaign.h:278:     g->wild_slot=world_perch_slot(g,habitat);
	mov	r1, r5	@, habitat
	mov	r0, r4	@, g
	bl	world_perch_slot		@
	mov	r3, r0	@ tmp472,
@ src/game/campaign.h:280:     if(world_observe_here(g)<0){g->flush_ticks=0;return;}
	mov	r0, r4	@, g
@ src/game/campaign.h:278:     g->wild_slot=world_perch_slot(g,habitat);
	str	r3, [r4, #292]	@ _200, g_42(D)->wild_slot
@ src/game/campaign.h:279:     g->encounter=habitat+1;
	str	r6, [r4, #296]	@ _199, g_42(D)->encounter
@ src/game/campaign.h:280:     if(world_observe_here(g)<0){g->flush_ticks=0;return;}
	bl	world_observe_here		@
@ src/game/campaign.h:280:     if(world_observe_here(g)<0){g->flush_ticks=0;return;}
	cmp	r0, #0	@ tmp473,
@ src/game/campaign.h:280:     if(world_observe_here(g)<0){g->flush_ticks=0;return;}
	movlt	r3, #0	@ tmp460,
@ src/game/campaign.h:281:     g->flush_ticks=1800; /* away briefly, gone thirty seconds, then home */
	ldrge	r3, .L998+12	@ tmp461,
	str	r3, [r4, #288]	@ tmp461,
	b	.L936		@
.L950:
@ src/game/campaign.h:340:     else if (keys & KEY_UP) { g->facing = 3; y--; }
	tst	r1, #64	@ keys,
	bne	.L996		@,
@ src/game/campaign.h:341:     else if (keys & KEY_DOWN) { g->facing = 0; y++; }
	ands	r0, r1, #128	@ _20, keys,
	beq	.L934		@,
@ src/game/campaign.h:341:     else if (keys & KEY_DOWN) { g->facing = 0; y++; }
	str	r6, [r4, #140]	@ h, g_42(D)->facing
@ src/game/campaign.h:341:     else if (keys & KEY_DOWN) { g->facing = 0; y++; }
	add	r8, r8, #1	@ y, y,
	b	.L949		@
.L995:
@ src/game/campaign_rules_data.h:34: unsigned world_exit_y(unsigned map) { return province_map[map].post_y; }
	ldr	r1, .L998	@ tmp463,
	rsb	r2, r5, r5, lsl #3	@ tmp390, map, map,
	add	r2, r1, r2, lsl #1	@ tmp392, tmp463, tmp390,
	ldrb	r2, [r2, #149]	@ zero_extendqisi2	@ _146, province_map[map_43].post_y
@ src/game/campaign.h:350:         else if(x==world_exit_x(map) && y==world_exit_y(map)) {
	cmp	r8, r2	@ y, _146
	bne	.L954		@,
@ src/game/campaign.h:352:             if(map==SEA_MAP) {map_arrival(g,0);g->notice=MAP_NOTICE_ARRIVAL;}
	cmp	r5, #12	@ map,
@ src/game/campaign.h:351:             g->encounter=g->flush_ticks=0;
	str	r3, [r4, #288]	@ tmp348, g_42(D)->flush_ticks
@ src/game/campaign.h:351:             g->encounter=g->flush_ticks=0;
	str	r3, [r4, #296]	@ tmp348, g_42(D)->encounter
@ src/game/campaign.h:352:             if(map==SEA_MAP) {map_arrival(g,0);g->notice=MAP_NOTICE_ARRIVAL;}
	beq	.L997		@,
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	ldr	r3, [r4, #240]	@ _26, g_42(D)->assist
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	cmp	r3, #0	@ _26,
	bne	.L958		@,
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	mov	r2, #1	@ tmp410,
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	ldr	r3, [r4, #204]	@ _27, g_42(D)->cleared_mask
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	ands	r3, r3, r2, lsl r5	@, tmp476, _27, tmp410,
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	streq	r2, [r4, #300]	@ tmp410, g_42(D)->notice
@ src/game/campaign.h:353:             else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
	beq	.L936		@,
.L958:
@ src/game/campaign.h:354:             else if(map+1==REGION_COUNT) {
	cmp	r5, #11	@ map,
	bne	.L959		@,
@ src/game/campaign.h:355:                 if(g->cleared_mask&(1u<<map))g->phase=WHARF_CONFIRM;
	ldr	r3, [r4, #204]	@ _30, g_42(D)->cleared_mask
@ src/game/campaign.h:355:                 if(g->cleared_mask&(1u<<map))g->phase=WHARF_CONFIRM;
	tst	r3, #2048	@ _30,
@ src/game/campaign.h:356:                 else g->notice=MAP_NOTICE_FINISH;
	moveq	r3, #2	@ tmp415,
	streq	r3, [r4, #300]	@ tmp415, g_42(D)->notice
@ src/game/campaign.h:355:                 if(g->cleared_mask&(1u<<map))g->phase=WHARF_CONFIRM;
	beq	.L936		@,
.L987:
@ src/game/campaign.h:355:                 if(g->cleared_mask&(1u<<map))g->phase=WHARF_CONFIRM;
	mov	r3, #21	@ tmp414,
	str	r3, [r4, #4]	@ tmp414,
	b	.L936		@
.L993:
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r3, [r4, #132]	@ _134, MEM[(const volatile struct GameState *)g_42(D)].map_x
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	ldr	r2, [r4, #136]	@ _137, MEM[(const volatile struct GameState *)g_42(D)].map_y
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r2, r2, #1	@ dy, _137,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r2	@ _141, dy
	mul	r1, r2, r1	@ _141, dy, _141
@ src/game/campaign.h:194:     int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
	sub	r3, r3, #9	@ dx, _134,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r2, r1	@ _141, _141
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r1, r3	@ _142, dx
	mla	r1, r3, r1, r2	@ _142, dx, _142, _141
@ src/game/campaign.h:314:         if (!approach && map == 0 && beside(g,world_dock_x(map),world_dock_y(map))) {
	cmp	r1, #1	@ _142,
@ src/game/campaign.h:195:     return dx*dx+dy*dy <= 1;
	mov	r3, r1	@ _142, _142
@ src/game/campaign.h:315:             g->phase = SEA_PORT;
	movle	r3, #14	@ tmp312,
	strle	r3, [r4, #4]	@ tmp312,
@ src/game/campaign.h:314:         if (!approach && map == 0 && beside(g,world_dock_x(map),world_dock_y(map))) {
	ble	.L936		@,
.L946:
@ src/game/campaign.h:333:         g->tutorial_page = 0;
	mov	r2, #0	@ tmp331,
@ src/game/campaign.h:334:         g->phase = TUTORIAL;
	mov	r3, #12	@ tmp332,
@ src/game/campaign.h:333:         g->tutorial_page = 0;
	str	r2, [r4, #344]	@ tmp331, g_42(D)->tutorial_page
@ src/game/campaign.h:334:         g->phase = TUTORIAL;
	str	r3, [r4, #4]	@ tmp332,
@ src/game/campaign.h:335:         return 1;
	b	.L936		@
.L996:
@ src/game/campaign.h:340:     else if (keys & KEY_UP) { g->facing = 3; y--; }
	mov	r3, #3	@ tmp338,
@ src/game/campaign.h:340:     else if (keys & KEY_UP) { g->facing = 3; y--; }
	sub	r8, r8, #1	@ y, y,
@ src/game/campaign.h:340:     else if (keys & KEY_UP) { g->facing = 3; y--; }
	str	r3, [r0, #140]	@ tmp338,
	b	.L949		@
.L964:
@ src/game/campaign.h:276:     if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
	mov	r3, #0	@ tmp459,
	str	r3, [r4, #296]	@ tmp459,
@ src/game/campaign.h:276:     if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
	b	.L936		@
.L997:
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	mov	r2, #2	@ tmp399,
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	mov	r0, #4	@ tmp400,
@ src/game/campaign.h:5:     g->region = map;
	str	r3, [r4, #124]	@ tmp348, g_42(D)->region
@ src/game/campaign.h:352:             if(map==SEA_MAP) {map_arrival(g,0);g->notice=MAP_NOTICE_ARRIVAL;}
	mov	r1, #3	@ tmp408,
@ src/game/campaign.h:6:     g->map_book = map;
	str	r3, [r4, #216]	@ tmp348, g_42(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r2, [r4, #132]	@ tmp399, g_42(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	r0, [r4, #136]	@ tmp400, g_42(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r2, [r4, #140]	@ tmp399, g_42(D)->facing
	b	.L988		@
.L959:
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	mov	r3, #0	@ tmp432,
@ src/game/campaign.h:9:     g->facing = 2;
	mov	ip, #2	@ tmp431,
@ src/game/campaign.h:358:             else {map_arrival(g,map+1);g->notice=MAP_NOTICE_ARRIVAL;}
	mov	r0, #3	@ tmp438,
@ src/game/campaign.h:358:             else {map_arrival(g,map+1);g->notice=MAP_NOTICE_ARRIVAL;}
	add	r5, r5, #1	@ _32, map,
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	rsb	r2, r5, r5, lsl #3	@ tmp419, _32, _32,
	add	r2, r1, r2, lsl #1	@ tmp421, tmp463, tmp419,
	ldrb	r1, [r2, #146]	@ zero_extendqisi2	@ _172, province_map[_32].guide_x
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldrb	lr, [r2, #147]	@ zero_extendqisi2	@ _175, province_map[_32].guide_y
@ src/game/campaign_rules_data.h:55: unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
	sub	r2, r1, #1	@ _173, _172,
@ src/game/campaign.h:5:     g->region = map;
	str	r5, [r4, #124]	@ _32, g_42(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	r5, [r4, #216]	@ _32, g_42(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r2, [r4, #132]	@ _173, g_42(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	lr, [r4, #136]	@ _175, g_42(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	ip, [r4, #140]	@ tmp431, g_42(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #296]	@ tmp432, g_42(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #288]	@ tmp432, g_42(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [r4, #284]	@ tmp432, g_42(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [r4, #304]	@ tmp432, g_42(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [r4, #292]	@ tmp432, g_42(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r3, [r4, #300]	@ tmp432, g_42(D)->notice
@ src/game/campaign.h:358:             else {map_arrival(g,map+1);g->notice=MAP_NOTICE_ARRIVAL;}
	str	r0, [r4, #300]	@ tmp438, g_42(D)->notice
	b	.L936		@
.L999:
	.align	2
.L998:
	.word	.LANCHOR0
	.word	-1431655765
	.word	.LANCHOR0+136
	.word	1800
	.size	map_input, .-map_input
	.align	2
	.global	rules_init
	.syntax unified
	.arm
	.type	rules_init, %function
rules_init:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:348:     for(unsigned i=0;i<sizeof *g;i++) state_bytes[i]=0;
	mov	r2, #0	@ tmp119,
	mov	r3, r0	@ ivtmp.693, g
@ src/game/rules.c:346: void rules_init(volatile GameState *g) {
	push	{r4, lr}	@
	add	r1, r0, #1440	@ _89, g,
.L1001:
@ src/game/rules.c:348:     for(unsigned i=0;i<sizeof *g;i++) state_bytes[i]=0;
	strb	r2, [r3], #1	@ tmp119, *_1
@ src/game/rules.c:348:     for(unsigned i=0;i<sizeof *g;i++) state_bytes[i]=0;
	cmp	r3, r1	@ ivtmp.693, _89
	bne	.L1001		@,
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	mov	r1, #1	@ tmp121,
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	mov	r3, #0	@ i,
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	mov	r4, #9	@ tmp129,
@ src/game/campaign.h:17:     g->trip_region = REGION_COUNT+1; /* no trip; 13 sits past the twelve shores and the sea */
	mov	lr, #13	@ tmp155,
@ src/game/campaign.h:23:     g->journal_return = OVERWORLD;
	mov	ip, #7	@ tmp175,
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r1, [r0, #4]	@ tmp121, g_4(D)->phase
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r2, [r0, #8]	@ tmp119, g_4(D)->habitat
@ src/game/rules.c:336:     g->phase=PLAY; g->habitat=0; g->selection=0;
	str	r2, [r0, #12]	@ tmp119, g_4(D)->selection
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #268]	@ tmp119, g_4(D)->badge_banner_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #276]	@ tmp119, g_4(D)->sad_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #280]	@ tmp119, g_4(D)->flock_ticks
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #692]	@ tmp119, g_4(D)->energy_earned
@ src/game/rules.c:337:     g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
	str	r2, [r0, #688]	@ tmp119, g_4(D)->productive_legs
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r4, [r0, #16]	@ tmp129, g_4(D)->energy
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r1, [r0, #20]	@ tmp121, g_4(D)->day
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	mov	r1, r3	@ tmp178, i
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #24]	@ tmp119, g_4(D)->time
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #28]	@ tmp119, g_4(D)->score
@ src/game/rules.c:338:     g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
	str	r2, [r0, #32]	@ tmp119, g_4(D)->seen
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r2, [r0, #36]	@ tmp119, g_4(D)->observations
@ src/game/rules.c:339:     g->observations=0; g->message=MSG_READY;
	str	r2, [r0, #40]	@ tmp119, g_4(D)->message
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #52]	@ tmp119, g_4(D)->location
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #56]	@ tmp119, g_4(D)->alert
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #60]	@ tmp119, g_4(D)->focus_ticks
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #64]	@ tmp119, g_4(D)->focus_pos
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #68]	@ tmp119, g_4(D)->focus_dir
@ src/game/rules.c:340:     g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r0, #72]	@ tmp119, g_4(D)->focus_misses
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #76]	@ tmp119, g_4(D)->focus_stage
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #80]	@ tmp119, g_4(D)->follow_left
@ src/game/rules.c:341:     g->focus_stage=0;g->follow_left=0;g->stamps=0;
	str	r2, [r0, #84]	@ tmp119, g_4(D)->stamps
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #264]	@ tmp119, g_4(D)->earned_badges
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #92]	@ tmp119, g_4(D)->airborne
@ src/game/rules.c:342:     g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
	str	r2, [r0, #96]	@ tmp119, g_4(D)->flight_ticks
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #100]	@ tmp119, g_4(D)->bird_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #104]	@ tmp119, g_4(D)->bird_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #108]	@ tmp119, g_4(D)->camera_x
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #112]	@ tmp119, g_4(D)->camera_y
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #116]	@ tmp119, g_4(D)->flight_dx
@ src/game/rules.c:343:     g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
	str	r2, [r0, #120]	@ tmp119, g_4(D)->flight_dy
@ src/game/campaign.h:16:     g->unlocked = 0;
	str	r2, [r0, #128]	@ tmp119, g_4(D)->unlocked
@ src/game/campaign.h:17:     g->trip_region = REGION_COUNT+1; /* no trip; 13 sits past the twelve shores and the sea */
	str	lr, [r0, #212]	@ tmp155, g_4(D)->trip_region
@ src/game/campaign.h:18:     g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;
	str	r2, [r0, #204]	@ tmp119, g_4(D)->cleared_mask
@ src/game/campaign.h:18:     g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;
	str	r2, [r0, #148]	@ tmp119, g_4(D)->atlas_page
@ src/game/campaign.h:18:     g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;
	str	r2, [r0, #680]	@ tmp119, g_4(D)->atlas_high
@ src/game/campaign.h:18:     g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;
	str	r2, [r0, #144]	@ tmp119, g_4(D)->atlas_seen
@ src/game/campaign.h:19:     for (unsigned i=0;i<4;i++) g->sound_queue[i]=0;
	str	r2, [r0, #664]	@ tmp119, g_4(D)->sound_queue[0]
	str	r2, [r0, #668]	@ tmp119, g_4(D)->sound_queue[1]
	str	r2, [r0, #672]	@ tmp119, g_4(D)->sound_queue[2]
	str	r2, [r0, #676]	@ tmp119, g_4(D)->sound_queue[3]
@ src/game/campaign.h:20:     g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
	str	r2, [r0, #220]	@ tmp119, g_4(D)->route_cursor
@ src/game/campaign.h:20:     g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
	str	r2, [r0, #224]	@ tmp119, g_4(D)->badge_page
@ src/game/campaign.h:20:     g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
	str	r2, [r0, #232]	@ tmp119, g_4(D)->boss_mask
@ src/game/campaign.h:20:     g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
	str	r2, [r0, #228]	@ tmp119, g_4(D)->badges
@ src/game/campaign.h:21:     g->assist = g->cheat_step = g->tide_pass = 0;
	str	r2, [r0, #244]	@ tmp119, g_4(D)->tide_pass
@ src/game/campaign.h:21:     g->assist = g->cheat_step = g->tide_pass = 0;
	str	r2, [r0, #236]	@ tmp119, g_4(D)->cheat_step
@ src/game/campaign.h:21:     g->assist = g->cheat_step = g->tide_pass = 0;
	str	r2, [r0, #240]	@ tmp119, g_4(D)->assist
@ src/game/campaign.h:22:     g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
	str	r2, [r0, #260]	@ tmp119, g_4(D)->flight_count
@ src/game/campaign.h:22:     g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
	str	r2, [r0, #256]	@ tmp119, g_4(D)->clean_count
@ src/game/campaign.h:22:     g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
	str	r2, [r0, #252]	@ tmp119, g_4(D)->flight_guard
@ src/game/campaign.h:22:     g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
	str	r2, [r0, #248]	@ tmp119, g_4(D)->time_chain
@ src/game/campaign.h:23:     g->journal_return = OVERWORLD;
	str	ip, [r0, #208]	@ tmp175, g_4(D)->journal_return
@ src/game/campaign.h:24:     g->crew = 0;
	str	r2, [r0, #420]	@ tmp119, g_4(D)->crew
.L1002:
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	add	r2, r3, #38	@ tmp177, i,
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	add	r3, r3, #1	@ i, i,
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	cmp	r3, #13	@ i,
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	str	r1, [r0, r2, lsl #2]	@ tmp178, g_4(D)->region_seen[i_96]
@ src/game/campaign.h:25:     for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
	bne	.L1002		@,
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	mov	r3, #2	@ tmp181,
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	mov	ip, #4	@ tmp182,
@ src/game/rules.c:351:     g->magic=0x46454154;g->phase=TITLE;
	ldr	r2, .L1006	@ tmp190,
@ src/game/campaign.h:5:     g->region = map;
	str	r1, [r0, #124]	@ tmp178, g_4(D)->region
@ src/game/rules.c:353: }
	pop	{r4, lr}	@
@ src/game/campaign.h:6:     g->map_book = map;
	str	r1, [r0, #216]	@ tmp178, g_4(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r3, [r0, #132]	@ tmp181, g_4(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	ip, [r0, #136]	@ tmp182, g_4(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r3, [r0, #140]	@ tmp181, g_4(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r1, [r0, #296]	@ tmp178, g_4(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r1, [r0, #288]	@ tmp178, g_4(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r1, [r0, #284]	@ tmp178, g_4(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r1, [r0, #304]	@ tmp178, g_4(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r1, [r0, #292]	@ tmp178, g_4(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r1, [r0, #300]	@ tmp178, g_4(D)->notice
@ src/game/rules.c:351:     g->magic=0x46454154;g->phase=TITLE;
	str	r2, [r0]	@ tmp190, g_4(D)->magic
@ src/game/rules.c:351:     g->magic=0x46454154;g->phase=TITLE;
	str	r1, [r0, #4]	@ tmp178, g_4(D)->phase
@ src/game/rules.c:352:     g->redraws=0;g->input_count=0;g->random_state=0;
	str	r1, [r0, #44]	@ tmp178, g_4(D)->redraws
@ src/game/rules.c:352:     g->redraws=0;g->input_count=0;g->random_state=0;
	str	r1, [r0, #48]	@ tmp178, g_4(D)->input_count
@ src/game/rules.c:352:     g->redraws=0;g->input_count=0;g->random_state=0;
	str	r1, [r0, #88]	@ tmp178, g_4(D)->random_state
@ src/game/rules.c:353: }
	bx	lr	@
.L1007:
	.align	2
.L1006:
	.word	1178943828
	.size	rules_init, .-rules_init
	.align	2
	.global	rules_watch_attempt
	.syntax unified
	.arm
	.type	rules_watch_attempt, %function
rules_watch_attempt:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 0
	@ frame_needed = 0, uses_anonymous_args = 0
@ src/game/rules.c:387:     g->focus_stage=0;g->follow_left=0;
	mov	r3, #0	@ tmp160,
@ src/game/rules.c:386: void rules_watch_attempt(volatile GameState *g) {
	push	{r4, lr}	@
@ src/game/rules.c:386: void rules_watch_attempt(volatile GameState *g) {
	mov	r4, r0	@ g, tmp211
@ src/game/rules.c:387:     g->focus_stage=0;g->follow_left=0;
	str	r3, [r0, #76]	@ tmp160, g_28(D)->focus_stage
@ src/game/rules.c:387:     g->focus_stage=0;g->follow_left=0;
	str	r3, [r0, #80]	@ tmp160, g_28(D)->follow_left
@ src/game/rules.c:388:     g->focus_pos=rules_focus_start(g)-field_focus_lead(g);
	bl	rules_focus_start		@
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r3, [r4, #124]	@ _52, MEM[(const volatile struct GameState *)g_28(D)].region
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [r4, #8]	@ _53, MEM[(const volatile struct GameState *)g_28(D)].habitat
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r1, .L1028	@ tmp162,
	add	r2, r2, r2, lsl #1	@ tmp168, _53, _53,
	add	r3, r3, r3, lsl #3	@ tmp165, _52, _52,
	add	r3, r3, r2	@ tmp169, tmp165, tmp168
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [r4, #12]	@ _55, MEM[(const volatile struct GameState *)g_28(D)].selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r1, r3	@ tmp170, tmp162, tmp169
	add	r3, r3, r2	@ tmp171, tmp170, _55
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _58, visits[_52][_56]
@ src/game/field_activity.h:22:     unsigned action=activity[id];
	add	r2, r1, r3	@ tmp175, tmp162, _58
@ src/game/field_activity.h:22:     unsigned action=activity[id];
	ldrb	lr, [r2, #1836]	@ zero_extendqisi2	@ action, activity[_58]
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	add	r2, r3, r3, lsl #1	@ tmp179, _58, _58,
	add	r2, r1, r2, lsl #3	@ tmp181, tmp162, tmp179,
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	ldr	r2, [r2, #420]	@ birds[_58].preferred, birds[_58].preferred
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	ldr	ip, [r4, #24]	@ _61, MEM[(const volatile struct GameState *)g_28(D)].time
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	cmp	ip, r2	@ _61, birds[_58].preferred
	beq	.L1026		@,
@ src/game/field_activity.h:24:     if(g->time==1 && action!=FIELD_FORAGE) return FIELD_REST;
	ldr	r2, [r4, #24]	@ _63, MEM[(const volatile struct GameState *)g_28(D)].time
@ src/game/field_activity.h:24:     if(g->time==1 && action!=FIELD_FORAGE) return FIELD_REST;
	sub	r1, r2, #1	@, tmp192,
	rsbs	r2, r1, #0	@ tmp192,,
	adc	r2, r2, r1	@ tmp192, tmp192,
	cmp	lr, #0	@ action,
	moveq	r2, #0	@ tmp192,
	cmp	r2, #0	@ tmp192,
	bne	.L1015		@,
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	ldr	r2, [r4, #8]	@ _64, MEM[(const volatile struct GameState *)g_28(D)].habitat
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	cmp	r2, #1	@ _64,
	moveq	r3, #6	@ prephitmp_75,
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	ldrne	r2, [r4, #24]	@ _65, MEM[(const volatile struct GameState *)g_28(D)].time
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	addne	r3, r3, r2	@ _66, _58, _65
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	andne	r3, r3, #1	@ _67, _66,
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	addne	r3, r3, #6	@ prephitmp_75, _67,
.L1010:
@ src/game/rules.c:389:     g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
	mov	r2, #0	@ tmp195,
@ src/game/rules.c:388:     g->focus_pos=rules_focus_start(g)-field_focus_lead(g);
	sub	r0, r0, r3	@ _2, _1, prephitmp_75
@ src/game/rules.c:388:     g->focus_pos=rules_focus_start(g)-field_focus_lead(g);
	str	r0, [r4, #64]	@ _2, g_28(D)->focus_pos
@ src/game/rules.c:389:     g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r4, #60]	@ tmp195, g_28(D)->focus_ticks
@ src/game/rules.c:389:     g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r4, #68]	@ tmp195, g_28(D)->focus_dir
@ src/game/rules.c:389:     g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
	str	r2, [r4, #72]	@ tmp195, g_28(D)->focus_misses
@ src/game/rules.c:390:     g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, .L1028+4	@ tmp199,
@ src/game/rules.c:390:     g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r2, [r4, #88]	@ _3, g_28(D)->random_state
@ src/game/rules.c:390:     g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r3, .L1028+8	@ tmp200,
	mla	r3, r1, r2, r3	@ _5, tmp199, _3, _5
@ src/game/rules.c:390:     g->random_state=g->random_state*1664525u+1013904223u;
	str	r3, [r4, #88]	@ _5, g_28(D)->random_state
@ src/game/rules.c:391:     g->airborne=g->random_state>>31;
	ldr	r3, [r4, #88]	@ _6, g_28(D)->random_state
@ src/game/rules.c:391:     g->airborne=g->random_state>>31;
	lsr	r3, r3, #31	@ _7, _6,
@ src/game/rules.c:391:     g->airborne=g->random_state>>31;
	str	r3, [r4, #92]	@ _7, g_28(D)->airborne
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	ldr	r3, [r4, #124]	@ _8, g_28(D)->region
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	cmp	r3, #11	@ _8,
	beq	.L1027		@,
.L1011:
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	ldr	r2, [r4, #92]	@ _11, g_28(D)->airborne
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	cmp	r2, #0	@ _11,
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	mov	r3, #7	@ tmp202,
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	moveq	r2, #4	@ iftmp.65_23,
	movne	r2, #6	@ iftmp.65_23,
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	str	r2, [r4, #4]	@ iftmp.65_23, g_28(D)->phase
@ src/game/rules.c:393:     g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
	str	r3, [r4, #40]	@ tmp202, g_28(D)->message
@ src/game/rules.c:394:     if(g->airborne) {
	ldr	r3, [r4, #92]	@ _12, g_28(D)->airborne
@ src/game/rules.c:394:     if(g->airborne) {
	cmp	r3, #0	@ _12,
	beq	.L1008		@,
@ src/game/rules.c:397:         g->camera_x=120;g->camera_y=56;
	mov	r0, #120	@ tmp205,
@ src/game/rules.c:397:         g->camera_x=120;g->camera_y=56;
	mov	r1, #56	@ tmp206,
@ src/game/rules.c:395:         g->bird_x=120+g->bird_x-g->camera_x;
	ldr	r3, [r4, #100]	@ _13, g_28(D)->bird_x
@ src/game/rules.c:395:         g->bird_x=120+g->bird_x-g->camera_x;
	ldr	r2, [r4, #108]	@ _15, g_28(D)->camera_x
@ src/game/rules.c:395:         g->bird_x=120+g->bird_x-g->camera_x;
	add	r3, r3, r0	@ _14, _13,
@ src/game/rules.c:395:         g->bird_x=120+g->bird_x-g->camera_x;
	sub	r3, r3, r2	@ _16, _14, _15
@ src/game/rules.c:395:         g->bird_x=120+g->bird_x-g->camera_x;
	str	r3, [r4, #100]	@ _16, g_28(D)->bird_x
@ src/game/rules.c:396:         g->bird_y=56+g->bird_y-g->camera_y;
	ldr	r3, [r4, #104]	@ _17, g_28(D)->bird_y
@ src/game/rules.c:396:         g->bird_y=56+g->bird_y-g->camera_y;
	ldr	r2, [r4, #112]	@ _19, g_28(D)->camera_y
@ src/game/rules.c:396:         g->bird_y=56+g->bird_y-g->camera_y;
	add	r3, r3, r1	@ _18, _17,
@ src/game/rules.c:396:         g->bird_y=56+g->bird_y-g->camera_y;
	sub	r3, r3, r2	@ _20, _18, _19
@ src/game/rules.c:396:         g->bird_y=56+g->bird_y-g->camera_y;
	str	r3, [r4, #104]	@ _20, g_28(D)->bird_y
@ src/game/rules.c:397:         g->camera_x=120;g->camera_y=56;
	str	r0, [r4, #108]	@ tmp205, g_28(D)->camera_x
@ src/game/rules.c:397:         g->camera_x=120;g->camera_y=56;
	str	r1, [r4, #112]	@ tmp206, g_28(D)->camera_y
@ src/game/rules.c:398:         g->flight_dx=(g->random_state&0x40000000u)?2:-2;
	ldr	r1, [r4, #88]	@ _21, g_28(D)->random_state
@ src/game/rules.c:398:         g->flight_dx=(g->random_state&0x40000000u)?2:-2;
	tst	r1, #1073741824	@ _21,
@ src/game/rules.c:399:         g->flight_dy=-1;g->flight_ticks=0;
	mvn	r2, #0	@ tmp208,
@ src/game/rules.c:399:         g->flight_dy=-1;g->flight_ticks=0;
	mov	r3, #0	@ tmp209,
@ src/game/rules.c:398:         g->flight_dx=(g->random_state&0x40000000u)?2:-2;
	mvneq	r1, #1	@ iftmp.66_24,
	movne	r1, #2	@ iftmp.66_24,
@ src/game/rules.c:398:         g->flight_dx=(g->random_state&0x40000000u)?2:-2;
	str	r1, [r4, #116]	@ iftmp.66_24, g_28(D)->flight_dx
@ src/game/rules.c:399:         g->flight_dy=-1;g->flight_ticks=0;
	str	r2, [r4, #120]	@ tmp208, g_28(D)->flight_dy
@ src/game/rules.c:399:         g->flight_dy=-1;g->flight_ticks=0;
	str	r3, [r4, #96]	@ tmp209, g_28(D)->flight_ticks
.L1008:
@ src/game/rules.c:401: }
	pop	{r4, lr}	@
	bx	lr	@
.L1027:
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	ldr	r3, [r4, #764]	@ _9, g_28(D)->trail_mode
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	cmp	r3, #0	@ _9,
	beq	.L1011		@,
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	ldr	r3, [r4, #836]	@ _10, g_28(D)->encounter_ticks
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	cmp	r3, #47	@ _10,
@ src/game/rules.c:392:     if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
	movhi	r3, #1	@ tmp201,
	strhi	r3, [r4, #92]	@ tmp201, g_28(D)->airborne
	b	.L1011		@
.L1026:
@ src/game/field_activity.h:84:     return lead[field_activity(g)];
	add	r1, r1, lr	@ tmp185, tmp162, action
	ldrb	r3, [r1, #1876]	@ zero_extendqisi2	@ prephitmp_75, lead[action_60]
	b	.L1010		@
.L1015:
	mov	r3, #10	@ prephitmp_75,
	b	.L1010		@
.L1029:
	.align	2
.L1028:
	.word	.LANCHOR0
	.word	1664525
	.word	1013904223
	.size	rules_watch_attempt, .-rules_watch_attempt
	.align	2
	.global	rules_input
	.syntax unified
	.arm
	.type	rules_input, %function
rules_input:
	@ Function supports interworking.
	@ args = 0, pretend = 0, frame = 80
	@ frame_needed = 0, uses_anonymous_args = 0
	push	{r4, r5, r6, r7, r8, r9, r10, fp, lr}	@
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ands	r2, r1, #256	@ _1, keys,
@ src/game/rules.c:492: int rules_input(volatile GameState *g, uint32_t keys) {
	mov	r4, r1	@ keys, tmp2553
	mov	fp, r0	@ g, tmp2552
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _2,
@ src/game/rules.c:492: int rules_input(volatile GameState *g, uint32_t keys) {
	sub	sp, sp, #84	@,,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	beq	.L1031		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #22	@ _2,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _3, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #11	@ _3,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _4, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #13	@ _4,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _5, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #4	@ _5,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _6, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #6	@ _6,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _7, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #5	@ _7,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _8, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #19	@ _8,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _9, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #18	@ _9,
	beq	.L1032		@,
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	ldr	r3, [r0, #4]	@ _10, g_44(D)->phase
@ src/game/rules.c:493:     if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
	cmp	r3, #21	@ _10,
	beq	.L1032		@,
@ src/game/rules.c:497:         g->menu_row=0;
	mov	r2, #0	@ tmp1469,
@ src/game/rules.c:496:         g->phase=PAUSE;
	mov	ip, #13	@ tmp1468,
@ src/game/rules.c:498:         g->menu_screen=5; /* refresh slot summaries before showing the menu */
	mov	r0, #5	@ tmp1470,
@ src/game/rules.c:499:         g->save_request=(4u<<8);
	mov	r1, #1024	@ tmp1471,
@ src/game/rules.c:494:         g->input_count++;
	ldr	r3, [fp, #48]	@ _11, g_44(D)->input_count
@ src/game/rules.c:494:         g->input_count++;
	add	r3, r3, #1	@ _12, _11,
	str	r3, [fp, #48]	@ _12, g_44(D)->input_count
@ src/game/rules.c:495:         g->pause_return=g->phase;
	ldr	r3, [fp, #4]	@ _13, g_44(D)->phase
@ src/game/rules.c:495:         g->pause_return=g->phase;
	str	r3, [fp, #384]	@ _13, g_44(D)->pause_return
@ src/game/rules.c:496:         g->phase=PAUSE;
	str	ip, [fp, #4]	@ tmp1468, g_44(D)->phase
@ src/game/rules.c:497:         g->menu_row=0;
	str	r2, [fp, #388]	@ tmp1469, g_44(D)->menu_row
@ src/game/rules.c:498:         g->menu_screen=5; /* refresh slot summaries before showing the menu */
	str	r0, [fp, #392]	@ tmp1470, g_44(D)->menu_screen
@ src/game/rules.c:499:         g->save_request=(4u<<8);
	str	r1, [fp, #396]	@ tmp1471, g_44(D)->save_request
@ src/game/rules.c:500:         g->save_result=0;
	str	r2, [fp, #400]	@ tmp1469, g_44(D)->save_result
@ src/game/rules.c:501:         return 1;
	b	.L1033		@
.L1032:
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r3, [fp, #4]	@ phase, g_44(D)->phase
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r8, [fp, #216]	@ map, g_44(D)->map_book
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	str	r3, [sp]	@ phase, %sfp
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r3, [fp, #132]	@ x, g_44(D)->map_x
	str	r3, [sp, #4]	@ x, %sfp
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r3, [fp, #136]	@ y, g_44(D)->map_y
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r7, [fp, #240]	@ assist, g_44(D)->assist
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	str	r3, [sp, #8]	@ y, %sfp
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r6, [fp, #76]	@ stage, g_44(D)->focus_stage
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r9, [fp, #72]	@ misses, g_44(D)->focus_misses
@ src/game/rules.c:505:     unsigned flush=g->flush_ticks,old_event=g->sound_event;
	ldr	r10, [fp, #288]	@ flush, g_44(D)->flush_ticks
@ src/game/rules.c:505:     unsigned flush=g->flush_ticks,old_event=g->sound_event;
	ldr	r5, [fp, #360]	@ old_event, g_44(D)->sound_event
.L1034:
@ src/game/rules.c:405:     g->input_count++;
	ldr	r3, [fp, #48]	@ _64, g_44(D)->input_count
@ src/game/rules.c:405:     g->input_count++;
	add	r3, r3, #1	@ _65, _64,
	str	r3, [fp, #48]	@ _65, g_44(D)->input_count
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	ldr	r3, [fp, #4]	@ _66, g_44(D)->phase
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	cmp	r3, #1	@ _66,
	beq	.L2041		@,
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	ldr	r3, [fp, #4]	@ _184, g_44(D)->phase
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	cmp	r3, #22	@ _184,
	beq	.L1045		@,
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	tst	r4, #8	@ keys,
	beq	.L1042		@,
.L1038:
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	ldr	r3, [fp, #4]	@ _188, g_44(D)->phase
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	cmp	r3, #1	@ _188,
	beq	.L1048		@,
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	ldr	r3, [fp, #4]	@ _189, g_44(D)->phase
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	cmp	r3, #5	@ _189,
	beq	.L1048		@,
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	ldr	r3, [fp, #4]	@ _190, g_44(D)->phase
@ src/game/campaign.h:475:     if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
	cmp	r3, #15	@ _190,
	beq	.L1048		@,
@ src/game/campaign.h:478:     if(g->phase==WHARF_CONFIRM) {
	ldr	r3, [fp, #4]	@ _2252, g_44(D)->phase
@ src/game/campaign.h:478:     if(g->phase==WHARF_CONFIRM) {
	cmp	r3, #21	@ _2252,
	beq	.L2042		@,
@ src/game/campaign.h:486:     if (g->phase==FINALE) {
	ldr	r3, [fp, #4]	@ _2253, g_44(D)->phase
@ src/game/campaign.h:486:     if (g->phase==FINALE) {
	cmp	r3, #20	@ _2253,
	movne	r1, #8	@ _2267,
	beq	.L2043		@,
.L1053:
@ src/game/campaign.h:492:     if (g->phase==PAUSE) return pause_input(g, keys);
	ldr	r3, [fp, #4]	@ _198, g_44(D)->phase
@ src/game/campaign.h:492:     if (g->phase==PAUSE) return pause_input(g, keys);
	cmp	r3, #13	@ _198,
	beq	.L2044		@,
@ src/game/campaign.h:493:     if(g->phase==TEAM_PICK)return team_input(g,keys);
	ldr	r3, [fp, #4]	@ _200, g_44(D)->phase
@ src/game/campaign.h:493:     if(g->phase==TEAM_PICK)return team_input(g,keys);
	cmp	r3, #24	@ _200,
	beq	.L2045		@,
@ src/game/campaign.h:494:     if(g->phase==FIELD_BOOK)return book_input(g,keys);
	ldr	r3, [fp, #4]	@ _202, g_44(D)->phase
@ src/game/campaign.h:494:     if(g->phase==FIELD_BOOK)return book_input(g,keys);
	cmp	r3, #23	@ _202,
	beq	.L2046		@,
@ src/game/campaign.h:495:     if(g->phase==JOURNAL && (keys&KEY_UP)) {
	ldr	r3, [fp, #4]	@ _204, g_44(D)->phase
@ src/game/campaign.h:495:     if(g->phase==JOURNAL && (keys&KEY_UP)) {
	cmp	r3, #3	@ _204,
	beq	.L2047		@,
.L1133:
@ src/game/campaign.h:504:     if (g->phase==SEA_PORT) return sea_port_input(g, keys);
	ldr	r3, [fp, #4]	@ _223, g_44(D)->phase
@ src/game/campaign.h:504:     if (g->phase==SEA_PORT) return sea_port_input(g, keys);
	cmp	r3, #14	@ _223,
	beq	.L2048		@,
@ src/game/campaign.h:505:     if (g->phase==SEAWATCH) return seawatch_input(g, keys);
	ldr	r3, [fp, #4]	@ _225, g_44(D)->phase
@ src/game/campaign.h:505:     if (g->phase==SEAWATCH) return seawatch_input(g, keys);
	cmp	r3, #15	@ _225,
	beq	.L2049		@,
@ src/game/campaign.h:506:     if (g->phase==PAN) return pan_input(g, keys);
	ldr	r3, [fp, #4]	@ _227, g_44(D)->phase
@ src/game/campaign.h:506:     if (g->phase==PAN) return pan_input(g, keys);
	cmp	r3, #16	@ _227,
	beq	.L2050		@,
@ src/game/campaign.h:507:     if (g->phase==ABOUT) {
	ldr	r3, [fp, #4]	@ _229, g_44(D)->phase
@ src/game/campaign.h:507:     if (g->phase==ABOUT) {
	cmp	r3, #17	@ _229,
	beq	.L2051		@,
@ src/game/campaign.h:511:     if (g->phase==GIFTS || g->phase==REWARD_ANIM) return gift_input(g,keys);
	ldr	r3, [fp, #4]	@ _231, g_44(D)->phase
@ src/game/campaign.h:511:     if (g->phase==GIFTS || g->phase==REWARD_ANIM) return gift_input(g,keys);
	cmp	r3, #19	@ _231,
	beq	.L1204		@,
@ src/game/campaign.h:511:     if (g->phase==GIFTS || g->phase==REWARD_ANIM) return gift_input(g,keys);
	ldr	r3, [fp, #4]	@ _232, g_44(D)->phase
@ src/game/campaign.h:511:     if (g->phase==GIFTS || g->phase==REWARD_ANIM) return gift_input(g,keys);
	cmp	r3, #18	@ _232,
	beq	.L1204		@,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	ldr	r3, [fp, #4]	@ _234,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	cmp	r3, #0	@ _234,
	beq	.L1213		@,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	ldr	r3, [fp, #4]	@ _235, g_44(D)->phase
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	cmp	r3, #9	@ _235,
	beq	.L1213		@,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	ldr	r3, [fp, #4]	@ _236, g_44(D)->phase
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	cmp	r3, #7	@ _236,
	beq	.L1213		@,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	ldr	r3, [fp, #4]	@ _237, g_44(D)->phase
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	cmp	r3, #1	@ _237,
	beq	.L1213		@,
.L1214:
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	ldr	r3, [fp, #4]	@ _239, g_44(D)->phase
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	cmp	r3, #0	@ _239,
	beq	.L2052		@,
.L1218:
@ src/game/guide_rules.h:141:     if (g->phase==JOURNAL && (keys&KEY_START)) {
	ldr	r2, [fp, #4]	@ _831, g_44(D)->phase
@ src/game/guide_rules.h:141:     if (g->phase==JOURNAL && (keys&KEY_START)) {
	lsr	r3, r1, #3	@ tmp1908, _2267,
	cmp	r2, #3	@ _831,
	movne	r3, #0	@, tmp1912
	andeq	r3, r3, #1	@,, tmp1912, tmp1908
	cmp	r3, #0	@ tmp1912,
	bne	.L2053		@,
@ src/game/guide_rules.h:145:     if (g->phase==TITLE && (keys & (KEY_START|KEY_A))) {
	ldr	r3, [fp, #4]	@ _833, g_44(D)->phase
@ src/game/guide_rules.h:145:     if (g->phase==TITLE && (keys & (KEY_START|KEY_A))) {
	cmp	r3, #0	@ _833,
	bne	.L1243		@,
@ src/game/guide_rules.h:145:     if (g->phase==TITLE && (keys & (KEY_START|KEY_A))) {
	tst	r4, #9	@ keys,
	bne	.L2054		@,
.L1243:
@ src/game/guide_rules.h:151:     if (g->phase==ROUTES && (keys & (KEY_START|KEY_SELECT))) {
	ldr	r3, [fp, #4]	@ _835, g_44(D)->phase
@ src/game/guide_rules.h:151:     if (g->phase==ROUTES && (keys & (KEY_START|KEY_SELECT))) {
	cmp	r3, #10	@ _835,
	beq	.L2055		@,
.L1244:
@ src/game/guide_rules.h:157:     if (g->phase==WARDROBE) {
	ldr	r3, [fp, #4]	@ _839, g_44(D)->phase
@ src/game/guide_rules.h:157:     if (g->phase==WARDROBE) {
	cmp	r3, #11	@ _839,
	beq	.L2056		@,
@ src/game/guide_rules.h:190:     if (g->phase==TUTORIAL) {
	ldr	r3, [fp, #4]	@ _895, g_44(D)->phase
@ src/game/guide_rules.h:190:     if (g->phase==TUTORIAL) {
	cmp	r3, #12	@ _895,
	beq	.L2057		@,
@ src/game/guide_rules.h:203:     if (g->phase!=NPC_DIALOG) return -1;
	ldr	r3, [fp, #4]	@ _908, g_44(D)->phase
@ src/game/guide_rules.h:203:     if (g->phase!=NPC_DIALOG) return -1;
	cmp	r3, #8	@ _908,
	beq	.L2058		@,
@ src/game/campaign.h:518:     if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
	ldr	r3, [fp, #4]	@ _242, g_44(D)->phase
@ src/game/campaign.h:518:     if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
	cmp	r3, #7	@ _242,
	beq	.L1354		@,
@ src/game/campaign.h:518:     if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
	ldr	r3, [fp, #4]	@ _243, g_44(D)->phase
@ src/game/campaign.h:518:     if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
	cmp	r3, #1	@ _243,
	beq	.L1354		@,
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	ldr	r3, [fp, #4]	@ _246, g_44(D)->phase
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	cmp	r3, #3	@ _246,
	beq	.L1361		@,
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	ldr	r3, [fp, #4]	@ _247, g_44(D)->phase
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	cmp	r3, #9	@ _247,
	beq	.L1361		@,
.L1358:
@ src/game/campaign.h:534:     if (g->phase == OVERWORLD) return map_input(g, keys);
	ldr	r3, [fp, #4]	@ _265, g_44(D)->phase
@ src/game/campaign.h:534:     if (g->phase == OVERWORLD) return map_input(g, keys);
	cmp	r3, #7	@ _265,
	beq	.L2059		@,
@ src/game/campaign.h:535:     if (g->phase == ROUTES) {
	ldr	r3, [fp, #4]	@ _267, g_44(D)->phase
@ src/game/campaign.h:535:     if (g->phase == ROUTES) {
	cmp	r3, #10	@ _267,
	beq	.L2060		@,
@ src/game/campaign.h:546:     if ((keys & KEY_START) && g->phase==RESULTS) { start_trip(g); return 1; }
	cmp	r1, #0	@ _2267,
	beq	.L1378		@,
@ src/game/campaign.h:546:     if ((keys & KEY_START) && g->phase==RESULTS) { start_trip(g); return 1; }
	ldr	r3, [fp, #4]	@ _281, g_44(D)->phase
@ src/game/campaign.h:546:     if ((keys & KEY_START) && g->phase==RESULTS) { start_trip(g); return 1; }
	cmp	r3, #2	@ _281,
	beq	.L1379		@,
.L1378:
@ src/game/campaign.h:547:     if (g->phase == RESULTS) {
	ldr	r3, [fp, #4]	@ _282, g_44(D)->phase
@ src/game/campaign.h:547:     if (g->phase == RESULTS) {
	cmp	r3, #2	@ _282,
	bne	.L1380		@,
@ src/game/campaign.h:548:         if (!(keys & KEY_B)) return 0;
	tst	r4, #2	@ keys,
	beq	.L1370		@,
@ src/game/campaign.h:549:         g->trip_region = REGION_COUNT+1; /* no trip, so the next talk opens a fresh survey */
	mov	r3, #13	@ tmp2131,
	str	r3, [fp, #212]	@ tmp2131, g_44(D)->trip_region
@ src/game/campaign.h:550:         g->phase = OVERWORLD;
	mov	r3, #7	@ tmp2132,
	str	r3, [fp, #4]	@ tmp2132, g_44(D)->phase
@ src/game/campaign.h:551:         return 1;
	b	.L1382		@
.L2041:
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	ands	r3, r4, #8	@ _67, keys,
	bne	.L2061		@,
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	ldr	r1, [fp, #268]	@ _68, g_44(D)->badge_banner_ticks
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	cmp	r1, #0	@ _68,
@ src/game/rules.c:407:     if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
	strne	r3, [fp, #268]	@ _67, g_44(D)->badge_banner_ticks
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	ldr	r3, [fp, #4]	@ _2258,
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	cmp	r3, #22	@ _2258,
	beq	.L1045		@,
.L1042:
@ src/game/campaign.h:478:     if(g->phase==WHARF_CONFIRM) {
	ldr	r3, [fp, #4]	@ _192, g_44(D)->phase
@ src/game/campaign.h:478:     if(g->phase==WHARF_CONFIRM) {
	cmp	r3, #21	@ _192,
	beq	.L2062		@,
@ src/game/campaign.h:486:     if (g->phase==FINALE) {
	ldr	r3, [fp, #4]	@ _195, g_44(D)->phase
@ src/game/campaign.h:486:     if (g->phase==FINALE) {
	cmp	r3, #20	@ _195,
	movne	r1, #0	@ _2267,
	bne	.L1053		@,
@ src/game/campaign.h:487:         if (keys & (KEY_A|KEY_B|KEY_START)) {
	tst	r4, #11	@ keys,
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	movne	r3, #0	@ tmp1505,
	strne	r3, [fp, #640]	@ tmp1505, g_44(D)->finale_ticks
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	movne	r3, #7	@ iftmp.77_197,
@ src/game/campaign.h:487:         if (keys & (KEY_A|KEY_B|KEY_START)) {
	beq	.L1382		@,
.L1056:
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	str	r3, [fp, #4]	@ iftmp.77_197, g_44(D)->phase
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	mov	r3, #2	@ tmp1507,
	str	r3, [fp, #300]	@ tmp1507, g_44(D)->notice
	b	.L1382		@
.L1031:
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	str	r3, [sp]	@ phase, %sfp
@ src/game/rules.c:404:     if(!(keys&(255u|KEY_R))) return 0;
	lsl	r3, r1, #23	@ _63, keys,
	lsr	r3, r3, #23	@ _63, _63,
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r8, [r0, #216]	@ map, g_44(D)->map_book
@ src/game/rules.c:404:     if(!(keys&(255u|KEY_R))) return 0;
	cmp	r3, #0	@ _63,
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r3, [r0, #132]	@ x, g_44(D)->map_x
	str	r3, [sp, #4]	@ x, %sfp
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	ldr	r3, [r0, #136]	@ y, g_44(D)->map_y
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r7, [r0, #240]	@ assist, g_44(D)->assist
@ src/game/rules.c:503:     unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
	str	r3, [sp, #8]	@ y, %sfp
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r6, [r0, #76]	@ stage, g_44(D)->focus_stage
@ src/game/rules.c:504:     unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
	ldr	r9, [r0, #72]	@ misses, g_44(D)->focus_misses
@ src/game/rules.c:505:     unsigned flush=g->flush_ticks,old_event=g->sound_event;
	ldr	r10, [r0, #288]	@ flush, g_44(D)->flush_ticks
@ src/game/rules.c:505:     unsigned flush=g->flush_ticks,old_event=g->sound_event;
	ldr	r5, [r0, #360]	@ old_event, g_44(D)->sound_event
@ src/game/rules.c:404:     if(!(keys&(255u|KEY_R))) return 0;
	bne	.L1034		@,
.L1370:
@ src/game/rules.c:506:     if(!handle_input(g,keys)) return 0;
	mov	r0, #0	@ <retval>,
.L1030:
@ src/game/rules.c:529: }
	add	sp, sp, #84	@,,
	@ sp needed	@
	pop	{r4, r5, r6, r7, r8, r9, r10, fp, lr}	@
	bx	lr	@
.L2061:
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	ldr	r3, [fp, #4]	@ _1509, g_44(D)->phase
@ src/game/campaign.h:468:     if(g->phase==RESTART_CONFIRM) {
	cmp	r3, #22	@ _1509,
	bne	.L1038		@,
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	add	r3, r3, #236	@ _1511, _1511,
	and	r3, r3, r4	@ _1511, _1511, keys
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	cmp	r3, #0	@ _1511,
	beq	.L1370		@,
.L1043:
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	ldr	r3, [fp, #684]	@ _186, g_44(D)->restart_return
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	str	r3, [fp, #4]	@ _186, g_44(D)->phase
.L1040:
@ src/game/campaign.h:472:         g->restart_return=0;
	mov	r3, #0	@ tmp1481,
	str	r3, [fp, #684]	@ tmp1481, g_44(D)->restart_return
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	ldr	r3, [fp, #360]	@ _15, g_44(D)->sound_event
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	cmp	r3, r5	@ _15, old_event
	bne	.L1033		@,
.L2065:
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	ldr	r3, [fp, #4]	@ _16, g_44(D)->phase
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	cmp	r3, #18	@ _16,
	beq	.L1033		@,
@ src/game/rules.c:511:     if(g->phase==HAPPY) return 1; /* record_bird chose the shutter sound */
	ldr	r3, [fp, #4]	@ _17, g_44(D)->phase
@ src/game/rules.c:511:     if(g->phase==HAPPY) return 1; /* record_bird chose the shutter sound */
	cmp	r3, #5	@ _17,
	beq	.L1033		@,
@ src/game/rules.c:512:     if(assist!=g->assist) cue=FX_FREE;
	ldr	r3, [fp, #240]	@ _18, g_44(D)->assist
@ src/game/rules.c:512:     if(assist!=g->assist) cue=FX_FREE;
	cmp	r3, r7	@ _18, assist
	bne	.L1577		@,
@ src/game/rules.c:513:     else if(map!=g->map_book) cue=FX_TRAVEL;
	ldr	r3, [fp, #216]	@ _19, g_44(D)->map_book
@ src/game/rules.c:513:     else if(map!=g->map_book) cue=FX_TRAVEL;
	cmp	r3, r8	@ _19, map
@ src/game/rules.c:513:     else if(map!=g->map_book) cue=FX_TRAVEL;
	movne	r1, #14	@ cue,
@ src/game/rules.c:513:     else if(map!=g->map_book) cue=FX_TRAVEL;
	beq	.L2063		@,
.L1497:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r3, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [fp, #360]	@ _1490, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _1491, _1490,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _1492, _1491,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, r1	@ _1493, _1492, cue
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [fp, #360]	@ _1493, g_44(D)->sound_event
.L1509:
	add	r2, fp, r3, lsl #2	@ _2314, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _1495, MEM <volatile uint32_t> [(volatile struct GameState *)_2314 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _1495,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2064		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L1509		@,
	b	.L1033		@
.L2062:
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	add	r3, r3, #237	@ _193, _193,
	and	r3, r3, r4	@ _193, _193, keys
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	cmp	r3, #0	@ _193,
	bne	.L1051		@,
@ src/game/campaign.h:480:         if(keys&(KEY_A|KEY_START)) {
	tst	r4, #9	@ keys,
	beq	.L1370		@,
.L1055:
@ src/game/campaign.h:5:     g->region = map;
	mov	r3, #0	@ tmp1486,
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	mov	r2, #2	@ tmp1488,
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	mov	lr, #4	@ tmp1489,
@ src/game/campaign.h:481:             map_arrival(g,0);g->map_x=world_dock_x(0);g->map_y=world_dock_y(0);
	mov	ip, #9	@ tmp1497,
@ src/game/campaign.h:481:             map_arrival(g,0);g->map_x=world_dock_x(0);g->map_y=world_dock_y(0);
	mov	r0, #1	@ tmp1498,
@ src/game/campaign.h:482:             g->phase=SEA_PORT;return 1;
	mov	r1, #14	@ tmp1499,
@ src/game/campaign.h:5:     g->region = map;
	str	r3, [fp, #124]	@ tmp1486, g_44(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	r3, [fp, #216]	@ tmp1486, g_44(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r2, [fp, #132]	@ tmp1488, g_44(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	lr, [fp, #136]	@ tmp1489, g_44(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r2, [fp, #140]	@ tmp1488, g_44(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #296]	@ tmp1486, g_44(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #288]	@ tmp1486, g_44(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #284]	@ tmp1486, g_44(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #304]	@ tmp1486, g_44(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #292]	@ tmp1486, g_44(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r3, [fp, #300]	@ tmp1486, g_44(D)->notice
@ src/game/campaign.h:481:             map_arrival(g,0);g->map_x=world_dock_x(0);g->map_y=world_dock_y(0);
	str	ip, [fp, #132]	@ tmp1497, g_44(D)->map_x
@ src/game/campaign.h:481:             map_arrival(g,0);g->map_x=world_dock_x(0);g->map_y=world_dock_y(0);
	str	r0, [fp, #136]	@ tmp1498, g_44(D)->map_y
@ src/game/campaign.h:482:             g->phase=SEA_PORT;return 1;
	str	r1, [fp, #4]	@ tmp1499, g_44(D)->phase
@ src/game/campaign.h:482:             g->phase=SEA_PORT;return 1;
	b	.L1382		@
.L1048:
@ src/game/campaign.h:476:         g->restart_return=g->phase;g->phase=RESTART_CONFIRM;return 1;
	mov	r3, #22	@ tmp1483,
@ src/game/campaign.h:476:         g->restart_return=g->phase;g->phase=RESTART_CONFIRM;return 1;
	ldr	r2, [fp, #4]	@ _191, g_44(D)->phase
@ src/game/campaign.h:476:         g->restart_return=g->phase;g->phase=RESTART_CONFIRM;return 1;
	str	r2, [fp, #684]	@ _191, g_44(D)->restart_return
@ src/game/campaign.h:476:         g->restart_return=g->phase;g->phase=RESTART_CONFIRM;return 1;
	str	r3, [fp, #4]	@ tmp1483, g_44(D)->phase
.L1382:
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	ldr	r3, [fp, #360]	@ _15, g_44(D)->sound_event
@ src/game/rules.c:509:     if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
	cmp	r3, r5	@ _15, old_event
	beq	.L2065		@,
.L1033:
@ src/game/rules.c:501:         return 1;
	mov	r0, #1	@ <retval>,
	b	.L1030		@
.L1045:
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	ldr	r3, .L2153	@ _185,
	and	r3, r3, r4	@ _185, _185, keys
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	cmp	r3, #0	@ _185,
	bne	.L1043		@,
@ src/game/campaign.h:470:         else if(keys==KEY_A)start_trip(g);
	cmp	r4, #1	@ keys,
	bne	.L1370		@,
@ src/game/campaign.h:470:         else if(keys==KEY_A)start_trip(g);
	mov	r0, fp	@, g
	bl	start_trip		@
	b	.L1040		@
.L1577:
@ src/game/rules.c:512:     if(assist!=g->assist) cue=FX_FREE;
	mov	r1, #15	@ cue,
	b	.L1497		@
.L2042:
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	add	r3, r3, #237	@ _2255, _2255,
	and	r3, r3, r4	@ _2255, _2255, keys
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	cmp	r3, #0	@ _2255,
	beq	.L1055		@,
.L1051:
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	mov	r3, #7	@ tmp1500,
	str	r3, [fp, #4]	@ tmp1500, g_44(D)->phase
@ src/game/campaign.h:479:         if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
	b	.L1382		@
.L2051:
@ src/game/campaign.h:508:         if (keys & (KEY_B|KEY_A|KEY_START|KEY_R)) { g->phase=TITLE; return 1; }
	add	r3, r3, #250	@ _230, _230,
	and	r3, r3, r4	@ _230, _230, keys
@ src/game/campaign.h:508:         if (keys & (KEY_B|KEY_A|KEY_START|KEY_R)) { g->phase=TITLE; return 1; }
	cmp	r3, #0	@ _230,
@ src/game/campaign.h:508:         if (keys & (KEY_B|KEY_A|KEY_START|KEY_R)) { g->phase=TITLE; return 1; }
	movne	r3, #0	@ tmp1820,
	strne	r3, [fp, #4]	@ tmp1820, g_44(D)->phase
@ src/game/campaign.h:508:         if (keys & (KEY_B|KEY_A|KEY_START|KEY_R)) { g->phase=TITLE; return 1; }
	bne	.L1382		@,
	b	.L1370		@
.L1380:
@ src/game/rules.c:410:     if(g->phase==HAPPY) {
	ldr	r3, [fp, #4]	@ _70, g_44(D)->phase
@ src/game/rules.c:410:     if(g->phase==HAPPY) {
	cmp	r3, #5	@ _70,
	beq	.L2066		@,
@ src/game/rules.c:417:     if(g->phase==FRAMING || g->phase==FOCUS) {
	ldr	r3, [fp, #4]	@ _75, g_44(D)->phase
@ src/game/rules.c:417:     if(g->phase==FRAMING || g->phase==FOCUS) {
	cmp	r3, #6	@ _75,
	beq	.L1383		@,
@ src/game/rules.c:417:     if(g->phase==FRAMING || g->phase==FOCUS) {
	ldr	r3, [fp, #4]	@ _76, g_44(D)->phase
@ src/game/rules.c:417:     if(g->phase==FRAMING || g->phase==FOCUS) {
	cmp	r3, #4	@ _76,
	beq	.L1383		@,
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	ands	r3, r4, #32	@ _110, keys,
	beq	.L1477		@,
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	ldr	r3, [fp, #8]	@ _111, g_44(D)->habitat
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	cmp	r3, #0	@ _111,
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	moveq	r3, #2	@ iftmp.70_113,
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	ldrne	r3, [fp, #8]	@ _112, g_44(D)->habitat
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	subne	r3, r3, #1	@ iftmp.70_113, _112,
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	str	r3, [fp, #8]	@ iftmp.70_113, g_44(D)->habitat
@ src/game/rules.c:454:     if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
	mov	r3, #0	@ tmp2392,
	str	r3, [fp, #40]	@ tmp2392, g_44(D)->message
	b	.L1382		@
.L1383:
@ src/game/rules.c:418:         if(keys&KEY_B) {
	ands	r3, r4, #2	@ i, keys,
	str	r3, [sp, #12]	@ i, %sfp
	bne	.L2067		@,
@ src/game/rules.c:424:         if(g->phase==FRAMING) {
	ldr	r3, [fp, #4]	@ _80, g_44(D)->phase
@ src/game/rules.c:424:         if(g->phase==FRAMING) {
	cmp	r3, #6	@ _80,
@ src/game/guide_rules.h:113:     if (keys&KEY_A) {
	and	r3, r4, #1	@ iftmp.157_1350, keys,
@ src/game/rules.c:424:         if(g->phase==FRAMING) {
	beq	.L2068		@,
@ src/game/rules.c:438:         if(!(keys&KEY_A)) return 0;
	cmp	r3, #0	@ iftmp.157_1350,
	beq	.L1370		@,
@ src/game/rules.c:439:         uint32_t lo=rules_focus_start(g);
	mov	r0, fp	@, g
	str	r3, [sp, #16]	@ iftmp.157_1350, %sfp
	bl	rules_focus_start		@
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	ldr	r1, [fp, #64]	@ _93, g_44(D)->focus_pos
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	cmp	r0, r1	@ lo, _93
	ldr	r3, [sp, #16]	@ iftmp.157_1350, %sfp
	bls	.L2069		@,
.L1396:
@ src/game/rules.c:449:             g->focus_misses++;g->message=MSG_MISS;
	mov	r2, #8	@ tmp2391,
@ src/game/rules.c:449:             g->focus_misses++;g->message=MSG_MISS;
	ldr	r3, [fp, #72]	@ _107, g_44(D)->focus_misses
@ src/game/rules.c:449:             g->focus_misses++;g->message=MSG_MISS;
	add	r3, r3, #1	@ _108, _107,
	str	r3, [fp, #72]	@ _108, g_44(D)->focus_misses
@ src/game/rules.c:449:             g->focus_misses++;g->message=MSG_MISS;
	str	r2, [fp, #40]	@ tmp2391, g_44(D)->message
@ src/game/rules.c:450:             if(g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	ldr	r3, [fp, #72]	@ _109, g_44(D)->focus_misses
@ src/game/rules.c:450:             if(g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	cmp	r3, #3	@ _109,
	bne	.L1382		@,
.L1476:
@ src/game/rules.c:420:             else if(g->focus_misses) leave_observation(g,MSG_FLED,1);
	mov	r1, #9	@,
	mov	r0, fp	@, g
	bl	leave_observation.constprop.0		@
	b	.L1382		@
.L2066:
@ src/game/rules.c:411:         if(g->focus_ticks>=12 && (keys&(KEY_A|KEY_B))) {
	ldr	r3, [fp, #60]	@ _71, g_44(D)->focus_ticks
@ src/game/rules.c:411:         if(g->focus_ticks>=12 && (keys&(KEY_A|KEY_B))) {
	cmp	r3, #11	@ _71,
	bls	.L1370		@,
@ src/game/rules.c:411:         if(g->focus_ticks>=12 && (keys&(KEY_A|KEY_B))) {
	tst	r4, #3	@ keys,
	beq	.L1370		@,
@ src/game/rules.c:412:             g->phase=g->seen==511?RESULTS:PLAY;
	ldr	r3, [fp, #32]	@ _73, g_44(D)->seen
@ src/game/rules.c:412:             g->phase=g->seen==511?RESULTS:PLAY;
	ldr	r2, .L2153+20	@ tmp2134,
@ src/game/rules.c:412:             g->phase=g->seen==511?RESULTS:PLAY;
	cmp	r3, r2	@ _73, tmp2134
	movne	r3, #1	@ iftmp.69_74,
	moveq	r3, #2	@ iftmp.69_74,
@ src/game/rules.c:412:             g->phase=g->seen==511?RESULTS:PLAY;
	str	r3, [fp, #4]	@ iftmp.69_74, g_44(D)->phase
	b	.L1382		@
.L1477:
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	tst	r4, #16	@ keys,
	beq	.L1479		@,
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	ldr	r2, [fp, #8]	@ _116, g_44(D)->habitat
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	cmp	r2, #2	@ _116,
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	ldrne	r3, [fp, #8]	@ _117, g_44(D)->habitat
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	addne	r3, r3, #1	@ _110, _117,
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	str	r3, [fp, #8]	@ _110, g_44(D)->habitat
@ src/game/rules.c:455:     else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
	mov	r3, #0	@ tmp2394,
	str	r3, [fp, #40]	@ tmp2394, g_44(D)->message
	b	.L1382		@
.L2067:
@ src/game/rules.c:419:             if(g->focus_stage) leave_observation(g,MSG_ESCAPE,1);
	ldr	r3, [fp, #76]	@ _78, g_44(D)->focus_stage
@ src/game/rules.c:419:             if(g->focus_stage) leave_observation(g,MSG_ESCAPE,1);
	cmp	r3, #0	@ _78,
	bne	.L2070		@,
@ src/game/rules.c:420:             else if(g->focus_misses) leave_observation(g,MSG_FLED,1);
	ldr	r3, [fp, #72]	@ _79, g_44(D)->focus_misses
@ src/game/rules.c:420:             else if(g->focus_misses) leave_observation(g,MSG_FLED,1);
	cmp	r3, #0	@ _79,
	bne	.L1476		@,
@ src/game/rules.c:65:     g->focus_stage=0;
	str	r3, [fp, #76]	@ _79, g_44(D)->focus_stage
@ src/game/rules.c:66:     g->follow_left=0;
	str	r3, [fp, #80]	@ _79, g_44(D)->follow_left
@ src/game/rules.c:67:     g->airborne=0;
	str	r3, [fp, #92]	@ _79, g_44(D)->airborne
@ src/game/rules.c:68:     g->phase=PLAY;
	mov	r3, #1	@ tmp2138,
	str	r3, [fp, #4]	@ tmp2138, g_44(D)->phase
@ src/game/rules.c:69:     g->message=message;
	mov	r3, #10	@ tmp2139,
	str	r3, [fp, #40]	@ tmp2139, g_44(D)->message
	b	.L1382		@
.L2047:
@ src/game/campaign.h:495:     if(g->phase==JOURNAL && (keys&KEY_UP)) {
	tst	r4, #64	@ keys,
	beq	.L1133		@,
@ src/game/campaign.h:496:         g->phase=FIELD_BOOK;g->book_page=0;
	mov	r3, #23	@ tmp1581,
	str	r3, [fp, #4]	@ tmp1581, g_44(D)->phase
@ src/game/campaign.h:496:         g->phase=FIELD_BOOK;g->book_page=0;
	mov	r3, #0	@ tmp1582,
	str	r3, [fp, #736]	@ tmp1582, g_44(D)->book_page
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	ldr	r3, [fp, #740]	@ _206, g_44(D)->favorite
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	cmp	r3, #0	@ _206,
	beq	.L1134		@,
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	ldr	r3, [fp, #740]	@ _207, g_44(D)->favorite
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	sub	r3, r3, #1	@ _209, _207,
.L1135:
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	str	r3, [fp, #732]	@ _209, g_44(D)->album_cursor
@ src/game/campaign.h:498:         g->visit_mask=g->region<REGION_COUNT?g->region:0;
	ldr	r3, [fp, #124]	@ _213, g_44(D)->region
@ src/game/campaign.h:498:         g->visit_mask=g->region<REGION_COUNT?g->region:0;
	cmp	r3, #11	@ _213,
@ src/game/campaign.h:498:         g->visit_mask=g->region<REGION_COUNT?g->region:0;
	movhi	r3, #0	@ iftmp.80_214,
@ src/game/campaign.h:498:         g->visit_mask=g->region<REGION_COUNT?g->region:0;
	ldrls	r3, [fp, #124]	@ iftmp.80_214, g_44(D)->region
@ src/game/campaign.h:498:         g->visit_mask=g->region<REGION_COUNT?g->region:0;
	str	r3, [fp, #820]	@ iftmp.80_214, g_44(D)->visit_mask
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #124]	@ _457, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #11	@ _457,
	bhi	.L1532		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r2, [fp, #124]	@ _458, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #212]	@ _459, MEM[(const volatile struct GameState *)g_44(D)].trip_region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r2, r3	@ _458, _459
	bne	.L1532		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #208]	@ _460, MEM[(const volatile struct GameState *)g_44(D)].journal_return
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #1	@ _460,
	bne	.L1532		@,
	mov	r0, fp	@, g
	bl	plan_options.part.0		@
.L1137:
@ src/game/campaign.h:500:         g->wish=0;
	mov	r3, #0	@ tmp1583,
	str	r3, [fp, #816]	@ tmp1583,
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	ldr	r3, [fp, #816]	@ _2198,
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	cmp	r3, #2	@ _2198,
	bls	.L1138		@,
	b	.L1382		@
.L1139:
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	ldr	r3, [fp, #816]	@ _217, g_44(D)->wish
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	add	r3, r3, #1	@ _218, _217,
	str	r3, [fp, #816]	@ _218,
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	ldr	r3, [fp, #816]	@ _219,
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	cmp	r3, #2	@ _219,
	bhi	.L1382		@,
.L1138:
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	ldr	r3, [fp, #816]	@ _220, g_44(D)->wish
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	lsr	r3, r0, r3	@ _221, _461, _220
@ src/game/campaign.h:501:         while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
	tst	r3, #1	@ _221,
	beq	.L1139		@,
	b	.L1382		@
.L2064:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [fp, #360]	@ _1496, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _1496, MEM <volatile uint32_t> [(volatile struct GameState *)_2314 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1033		@
.L2063:
@ src/game/rules.c:514:     else if(phase==OVERWORLD && g->phase==OVERWORLD) {
	ldr	r3, [sp]	@ phase, %sfp
	cmp	r3, #7	@ phase,
	beq	.L2071		@,
.L1498:
@ src/game/rules.c:519:     } else if(g->phase==NPC_DIALOG) cue=FX_TALK;
	ldr	r3, [fp, #4]	@ _26, g_44(D)->phase
@ src/game/rules.c:519:     } else if(g->phase==NPC_DIALOG) cue=FX_TALK;
	cmp	r3, #8	@ _26,
@ src/game/rules.c:519:     } else if(g->phase==NPC_DIALOG) cue=FX_TALK;
	moveq	r1, #7	@ cue,
@ src/game/rules.c:519:     } else if(g->phase==NPC_DIALOG) cue=FX_TALK;
	beq	.L1497		@,
@ src/game/rules.c:520:     else if(g->phase==WARDROBE) cue=FX_CLOTH;
	ldr	r3, [fp, #4]	@ _27, g_44(D)->phase
@ src/game/rules.c:520:     else if(g->phase==WARDROBE) cue=FX_CLOTH;
	cmp	r3, #11	@ _27,
@ src/game/rules.c:520:     else if(g->phase==WARDROBE) cue=FX_CLOTH;
	moveq	r1, #2	@ cue,
@ src/game/rules.c:520:     else if(g->phase==WARDROBE) cue=FX_CLOTH;
	beq	.L1497		@,
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	ldr	r3, [fp, #4]	@ _28, g_44(D)->phase
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	cmp	r3, #6	@ _28,
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	ldr	r3, [sp]	@ phase, %sfp
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	beq	.L2072		@,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r3, #6	@ phase,
	beq	.L1502		@,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r6, #0	@ stage,
	bne	.L1505		@,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	ldr	r3, [fp, #76]	@ _30, g_44(D)->focus_stage
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r3, #0	@ _30,
	bne	.L1588		@,
.L1505:
@ src/game/rules.c:523:     else if(phase==PLAY && g->phase==FOCUS) cue=FX_PEEK;
	ldr	r3, [sp]	@ phase, %sfp
	cmp	r3, #1	@ phase,
	bne	.L1503		@,
@ src/game/rules.c:523:     else if(phase==PLAY && g->phase==FOCUS) cue=FX_PEEK;
	ldr	r3, [fp, #4]	@ _31, g_44(D)->phase
@ src/game/rules.c:523:     else if(phase==PLAY && g->phase==FOCUS) cue=FX_PEEK;
	cmp	r3, #4	@ _31,
@ src/game/rules.c:523:     else if(phase==PLAY && g->phase==FOCUS) cue=FX_PEEK;
	moveq	r1, #16	@ cue,
@ src/game/rules.c:523:     else if(phase==PLAY && g->phase==FOCUS) cue=FX_PEEK;
	beq	.L1497		@,
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	ldr	r3, [fp, #72]	@ _1512, g_44(D)->focus_misses
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	cmp	r3, r9	@ _1512, misses
	bhi	.L1595		@,
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	ldr	r3, [fp, #4]	@ _1518, g_44(D)->phase
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	cmp	r3, #1	@ _1518,
	beq	.L1506		@,
.L1507:
@ src/game/rules.c:510:     unsigned cue=FX_PAGE;
	tst	r4, #2	@ keys,
	movne	r1, #13	@ cue,
	moveq	r1, #1	@ cue,
	b	.L1497		@
.L1213:
@ src/game/campaign.h:166:     unsigned step = g->cheat_step;
	ldr	r3, [fp, #236]	@ step, g_44(D)->cheat_step
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	cmp	r3, #0	@ step,
	bne	.L1215		@,
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	tst	r4, #64	@ keys,
	beq	.L1216		@,
@ src/game/campaign.h:186:         g->cheat_step = step;
	mov	r3, #1	@ tmp1839,
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	ldr	r2, [fp, #424]	@ _1603, g_44(D)->game_ticks
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	str	r2, [fp, #428]	@ _1603, g_44(D)->cheat_ticks
@ src/game/campaign.h:186:         g->cheat_step = step;
	str	r3, [fp, #236]	@ tmp1839,
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	ldr	r3, [fp, #4]	@ _1091,
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	cmp	r3, #0	@ _1091,
	bne	.L1218		@,
.L1217:
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	ldr	r3, [fp, #388]	@ _816, g_44(D)->menu_row
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	cmp	r3, #0	@ _816,
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	moveq	r3, #3	@ iftmp.131_822,
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	ldrne	r3, [fp, #388]	@ _817, g_44(D)->menu_row
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	subne	r3, r3, #1	@ iftmp.131_822, _817,
.L1233:
@ src/game/campaign.h:397:         g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
	str	r3, [fp, #388]	@ iftmp.131_822, g_44(D)->menu_row
@ src/game/campaign.h:399:         return 1;
	b	.L1382		@
.L1479:
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	ands	r3, r4, #64	@ _120, keys,
	beq	.L1481		@,
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	ldr	r3, [fp, #12]	@ _121, g_44(D)->selection
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	cmp	r3, #0	@ _121,
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	moveq	r3, #2	@ iftmp.72_123,
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	ldrne	r3, [fp, #12]	@ _122, g_44(D)->selection
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	subne	r3, r3, #1	@ iftmp.72_123, _122,
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	str	r3, [fp, #12]	@ iftmp.72_123, g_44(D)->selection
@ src/game/rules.c:456:     else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
	mov	r3, #0	@ tmp2395,
	str	r3, [fp, #40]	@ tmp2395, g_44(D)->message
	b	.L1382		@
.L2044:
@ src/game/guide_rules.h:85:     unsigned screen=g->menu_screen;
	ldr	r3, [fp, #392]	@ screen, g_44(D)->menu_screen
@ src/game/guide_rules.h:86:     if(screen==MENU_IMPORTED) {
	cmp	r3, #11	@ screen,
	beq	.L2073		@,
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	ldr	r2, .L2153	@ _1645,
@ src/game/guide_rules.h:91:     if(screen==MENU_IMPORT || screen==MENU_REPLACE) {
	sub	r1, r3, #9	@ _287, screen,
@ src/game/guide_rules.h:91:     if(screen==MENU_IMPORT || screen==MENU_REPLACE) {
	cmp	r1, #1	@ _287,
@ src/game/campaign.h:469:         if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
	and	r2, r2, r4	@ _1645, _1645, keys
@ src/game/guide_rules.h:91:     if(screen==MENU_IMPORT || screen==MENU_REPLACE) {
	bls	.L2074		@,
@ src/game/guide_rules.h:100:     if (keys&(KEY_B|KEY_R)) {
	cmp	r2, #0	@ _1645,
	beq	.L1067		@,
@ src/game/guide_rules.h:101:         if (screen==2 && g->pause_return==TITLE) {
	cmp	r3, #2	@ screen,
	bne	.L1068		@,
@ src/game/guide_rules.h:101:         if (screen==2 && g->pause_return==TITLE) {
	ldr	r3, [fp, #384]	@ _297, g_44(D)->pause_return
@ src/game/guide_rules.h:101:         if (screen==2 && g->pause_return==TITLE) {
	cmp	r3, #0	@ _297,
	beq	.L2075		@,
.L1069:
@ src/game/guide_rules.h:105:         else if (screen<=2) g->menu_screen=0;
	mov	r3, #0	@ tmp1523,
	str	r3, [fp, #392]	@ tmp1523, g_44(D)->menu_screen
.L1071:
@ src/game/guide_rules.h:106:         g->menu_row=0;
	mov	r3, #0	@ tmp1524,
	str	r3, [fp, #388]	@ tmp1524, g_44(D)->menu_row
@ src/game/guide_rules.h:107:         return 1;
	b	.L1382		@
.L2045:
@ src/game/expedition.h:23:     if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
	ands	r0, r4, #2	@ i, keys,
@ src/game/expedition.h:22:     unsigned i=g->crew_cursor;
	ldr	r3, [fp, #724]	@ i, g_44(D)->crew_cursor
@ src/game/expedition.h:23:     if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
	beq	.L1095		@,
@ src/game/expedition.h:23:     if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
	mov	r3, #14	@ tmp1553,
	str	r3, [fp, #4]	@ tmp1553, g_44(D)->phase
@ src/game/expedition.h:23:     if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
	mov	r3, #0	@ tmp1554,
	str	r3, [fp, #724]	@ tmp1554, g_44(D)->crew_cursor
	b	.L1382		@
.L2068:
@ src/game/rules.c:425:             if(keys&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT)) move_camera(g,keys);
	tst	r4, #240	@ keys,
	bne	.L1389		@,
@ src/game/rules.c:426:             if(keys&KEY_A) {
	cmp	r3, #0	@ iftmp.157_1350,
	beq	.L1370		@,
.L1392:
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [fp, #100]	@ _1130, MEM[(const volatile struct GameState *)g_44(D)].bird_x
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [fp, #108]	@ _1131, MEM[(const volatile struct GameState *)g_44(D)].camera_x
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r2	@ dx_1132, _1130, _1131
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	add	r3, r3, #14	@ _1137, dx_1132,
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	cmp	r3, #28	@ _1137,
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [fp, #104]	@ _1133, MEM[(const volatile struct GameState *)g_44(D)].bird_y
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [fp, #112]	@ _1134, MEM[(const volatile struct GameState *)g_44(D)].camera_y
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	bhi	.L1391		@,
@ src/game/rules.c:83:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r2	@ dy_1135, _1133, _1134
@ src/game/rules.c:84:     return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
	add	r3, r3, #10	@ _1139, dy_1135,
	cmp	r3, #20	@ _1139,
	bhi	.L1391		@,
@ src/game/rules.c:428:                     g->phase=FOCUS;g->message=MSG_FOCUS;
	mov	r3, #4	@ tmp2147,
	str	r3, [fp, #4]	@ tmp2147, g_44(D)->phase
@ src/game/rules.c:428:                     g->phase=FOCUS;g->message=MSG_FOCUS;
	mov	r3, #7	@ tmp2148,
	str	r3, [fp, #40]	@ tmp2148, g_44(D)->message
@ src/game/rules.c:430:                     g->flight_ticks &= ~(FOCUS_PERIOD-1u);
	ldr	r3, [fp, #96]	@ _84, g_44(D)->flight_ticks
@ src/game/rules.c:430:                     g->flight_ticks &= ~(FOCUS_PERIOD-1u);
	bic	r3, r3, #3	@ _85, _84,
	str	r3, [fp, #96]	@ _85, g_44(D)->flight_ticks
	b	.L1382		@
.L2046:
@ src/game/expedition.h:191:     if(keys&KEY_B)g->phase=JOURNAL;
	tst	r4, #2	@ keys,
@ src/game/expedition.h:191:     if(keys&KEY_B)g->phase=JOURNAL;
	movne	r3, #3	@ tmp1567,
	strne	r3, [fp, #4]	@ tmp1567, g_44(D)->phase
@ src/game/expedition.h:191:     if(keys&KEY_B)g->phase=JOURNAL;
	bne	.L1382		@,
@ src/game/expedition.h:192:     else if(keys&(KEY_UP|KEY_DOWN))g->book_page=book_next(g->book_page,5,keys&KEY_UP);
	ands	r1, r4, #192	@ _387, keys,
	beq	.L1112		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	tst	r4, #64	@ keys,
@ src/game/expedition.h:192:     else if(keys&(KEY_UP|KEY_DOWN))g->book_page=book_next(g->book_page,5,keys&KEY_UP);
	ldr	r3, [fp, #736]	@ _388, g_44(D)->book_page
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	beq	.L1113		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #0	@ _388,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	subne	r3, r3, #1	@ _391, _388,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	moveq	r3, #4	@ _391,
.L1114:
@ src/game/expedition.h:192:     else if(keys&(KEY_UP|KEY_DOWN))g->book_page=book_next(g->book_page,5,keys&KEY_UP);
	str	r3, [fp, #736]	@ _391, g_44(D)->book_page
	b	.L1382		@
.L2043:
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	mov	r3, #0	@ tmp1506,
	str	r3, [fp, #640]	@ tmp1506, g_44(D)->finale_ticks
@ src/game/campaign.h:488:             g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
	mov	r3, #21	@ iftmp.77_197,
	b	.L1056		@
.L1204:
@ src/game/guide_rules.h:51:     if (g->phase==REWARD_ANIM) {
	ldr	r3, [fp, #4]	@ _757,
@ src/game/guide_rules.h:51:     if (g->phase==REWARD_ANIM) {
	cmp	r3, #18	@ _757,
	beq	.L2076		@,
@ src/game/guide_rules.h:65:     if (keys&(KEY_B|KEY_R)) {
	ldr	r3, .L2153	@ _762,
	and	r3, r3, r4	@ _762, _762, keys
@ src/game/guide_rules.h:65:     if (keys&(KEY_B|KEY_R)) {
	cmp	r3, #0	@ _762,
	bne	.L2077		@,
@ src/game/guide_rules.h:73:     if (keys&(KEY_LEFT|KEY_UP|KEY_RIGHT|KEY_DOWN)) {
	tst	r4, #240	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:74:         unsigned selected=gift_next(g,g->menu_row,(keys&(KEY_LEFT|KEY_UP))!=0);
	tst	r4, #96	@ keys,
	movne	r2, #1	@,
	moveq	r2, #0	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:74:         unsigned selected=gift_next(g,g->menu_row,(keys&(KEY_LEFT|KEY_UP))!=0);
	ldr	r1, [fp, #388]	@ _768, g_44(D)->menu_row
@ src/game/guide_rules.h:74:         unsigned selected=gift_next(g,g->menu_row,(keys&(KEY_LEFT|KEY_UP))!=0);
	bl	gift_next		@
@ src/game/guide_rules.h:75:         if (selected==g->menu_row) return 0;
	ldr	r3, [fp, #388]	@ _773, g_44(D)->menu_row
@ src/game/guide_rules.h:75:         if (selected==g->menu_row) return 0;
	cmp	r0, r3	@ selected, _773
@ src/game/guide_rules.h:76:         g->menu_row=selected;
	strne	r0, [fp, #388]	@ selected, g_44(D)->menu_row
@ src/game/guide_rules.h:75:         if (selected==g->menu_row) return 0;
	bne	.L1382		@,
	b	.L1370		@
.L2070:
@ src/game/rules.c:419:             if(g->focus_stage) leave_observation(g,MSG_ESCAPE,1);
	mov	r1, #12	@,
	mov	r0, fp	@, g
	bl	leave_observation.constprop.0		@
	b	.L1382		@
.L1215:
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	ldr	r0, [fp, #424]	@ _776, g_44(D)->game_ticks
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	ldr	ip, [fp, #428]	@ _777, g_44(D)->cheat_ticks
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	sub	r0, r0, ip	@ _778, _776, _777
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	cmp	r0, #30	@ _778,
	bls	.L1219		@,
@ src/game/campaign.h:169:     if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
	mov	r3, #0	@ tmp1841,
	str	r3, [fp, #236]	@ tmp1841, g_44(D)->cheat_step
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	ands	r3, r4, #64	@ _815, keys,
	beq	.L1216		@,
@ src/game/campaign.h:186:         g->cheat_step = step;
	mov	r2, #1	@ tmp2518,
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	ldr	r0, [fp, #424]	@ _1082, g_44(D)->game_ticks
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	str	r0, [fp, #428]	@ _1082, g_44(D)->cheat_ticks
@ src/game/campaign.h:186:         g->cheat_step = step;
	str	r2, [fp, #236]	@ tmp2518, g_44(D)->cheat_step
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	ldr	r2, [fp, #4]	@ _2247, g_44(D)->phase
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	cmp	r2, #0	@ _2247,
	bne	.L1218		@,
.L1518:
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	cmp	r3, #0	@ _815,
	bne	.L1217		@,
.L1235:
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	ldr	r3, [fp, #388]	@ _819, g_44(D)->menu_row
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	cmp	r3, #3	@ _819,
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	ldrne	r3, [fp, #388]	@ _820, g_44(D)->menu_row
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	moveq	r3, #0	@ iftmp.131_822,
@ src/game/campaign.h:398:                                    : (g->menu_row==3 ? 0 : g->menu_row+1);
	addne	r3, r3, #1	@ iftmp.131_822, _820,
	b	.L1233		@
.L2071:
@ src/game/rules.c:514:     else if(phase==OVERWORLD && g->phase==OVERWORLD) {
	ldr	r3, [fp, #4]	@ _20, g_44(D)->phase
@ src/game/rules.c:514:     else if(phase==OVERWORLD && g->phase==OVERWORLD) {
	cmp	r3, #7	@ _20,
	bne	.L1498		@,
@ src/game/rules.c:515:         if(g->flush_ticks>flush) cue=FX_WINGS;
	ldr	r3, [fp, #288]	@ _21, g_44(D)->flush_ticks
@ src/game/rules.c:515:         if(g->flush_ticks>flush) cue=FX_WINGS;
	cmp	r3, r10	@ _21, flush
	bhi	.L1584		@,
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	ldr	r3, [fp, #132]	@ _22, g_44(D)->map_x
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	ldr	r2, [sp, #4]	@ x, %sfp
	cmp	r3, r2	@ _22, x
	beq	.L2078		@,
.L1499:
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	ldr	r3, [fp, #304]	@ _24, g_44(D)->start_habitat
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	cmp	r3, #1	@ _24,
	movne	r1, #3	@ cue,
	moveq	r1, #4	@ cue,
	b	.L1497		@
.L2048:
@ src/game/guide_rules.h:276:     unsigned count=rules_count(g->crew);
	ldr	r3, [fp, #420]	@ bits, g_44(D)->crew
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	cmp	r3, #0	@ bits,
	beq	.L1141		@,
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r2, #0	@ n,
.L1142:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r1, r3, #1	@ _465, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r2, r2, r1	@ n, n, _465
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1142		@,
@ src/game/guide_rules.h:278:     if((keys&KEY_SELECT) && count>=SEA_CREW) {
	cmp	r2, #3	@ n,
	movls	r1, #0	@ tmp1592,
	movhi	r1, #1	@ tmp1592,
@ src/game/guide_rules.h:277:     unsigned pages=(count+SEA_CREW-1)>>2;if(!pages)pages=1;
	add	r2, r2, #3	@ _469, n,
@ src/game/guide_rules.h:278:     if((keys&KEY_SELECT) && count>=SEA_CREW) {
	ands	r1, r1, r4, lsr #2	@, tmp2589, tmp1592, keys,
@ src/game/guide_rules.h:277:     unsigned pages=(count+SEA_CREW-1)>>2;if(!pages)pages=1;
	lsr	r2, r2, #2	@ pages, _469,
@ src/game/guide_rules.h:278:     if((keys&KEY_SELECT) && count>=SEA_CREW) {
	bne	.L2079		@,
@ src/game/guide_rules.h:282:     if(pages>1) {
	cmp	r2, #1	@ pages,
	bls	.L1141		@,
@ src/game/guide_rules.h:283:         unsigned page=g->crew_cursor>>2;if(page>=pages)page=0;
	ldr	r1, [fp, #724]	@ _474, g_44(D)->crew_cursor
@ src/game/guide_rules.h:283:         unsigned page=g->crew_cursor>>2;if(page>=pages)page=0;
	cmp	r2, r1, lsr #2	@ pages, _474,
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	and	r0, r4, #16	@ _2201, keys,
@ src/game/guide_rules.h:283:         unsigned page=g->crew_cursor>>2;if(page>=pages)page=0;
	lsr	r1, r1, #2	@ page, _474,
@ src/game/guide_rules.h:283:         unsigned page=g->crew_cursor>>2;if(page>=pages)page=0;
	bhi	.L1144		@,
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	cmp	r0, #0	@ _2201,
	bne	.L1533		@,
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	tst	r4, #32	@ keys,
	bne	.L1146		@,
.L1141:
@ src/game/guide_rules.h:287:     if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
	tst	r4, #2	@ keys,
@ src/game/guide_rules.h:287:     if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
	movne	r3, #7	@ tmp1602,
	strne	r3, [fp, #4]	@ tmp1602, g_44(D)->phase
@ src/game/guide_rules.h:287:     if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
	bne	.L1382		@,
@ src/game/guide_rules.h:288:     if (keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:289:         if (g->assist || rules_count(g->crew)>=SEA_CREW) {
	ldr	r2, [fp, #240]	@ n, g_44(D)->assist
@ src/game/guide_rules.h:289:         if (g->assist || rules_count(g->crew)>=SEA_CREW) {
	cmp	r2, #0	@ n,
	bne	.L1150		@,
@ src/game/guide_rules.h:289:         if (g->assist || rules_count(g->crew)>=SEA_CREW) {
	ldr	r3, [fp, #420]	@ bits, g_44(D)->crew
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	cmp	r3, #0	@ bits,
	beq	.L1382		@,
.L1151:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r1, r3, #1	@ _491, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r2, r2, r1	@ n, n, _491
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1151		@,
@ src/game/guide_rules.h:289:         if (g->assist || rules_count(g->crew)>=SEA_CREW) {
	cmp	r2, #3	@ n,
	bls	.L1382		@,
.L1150:
@ src/game/guide_rules.h:290:             g->squad=field_team(g);
	mov	r0, fp	@, g
	bl	field_team		@
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	mov	r3, #0	@ tmp1610,
@ src/game/guide_rules.h:290:             g->squad=field_team(g);
	mov	r2, r0	@ tmp2559,
@ src/game/campaign.h:5:     g->region = map;
	mov	ip, #12	@ tmp1605,
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	mov	r1, #3	@ tmp1608,
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	mov	r0, #5	@ tmp1607,
@ src/game/campaign.h:9:     g->facing = 2;
	mov	lr, #2	@ tmp1609,
@ src/game/guide_rules.h:290:             g->squad=field_team(g);
	str	r2, [fp, #696]	@ _495, g_44(D)->squad
@ src/game/campaign.h:5:     g->region = map;
	str	ip, [fp, #124]	@ tmp1605, g_44(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	ip, [fp, #216]	@ tmp1605, g_44(D)->map_book
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r0, [fp, #132]	@ tmp1607, g_44(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	r1, [fp, #136]	@ tmp1608, g_44(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	lr, [fp, #140]	@ tmp1609, g_44(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #296]	@ tmp1610, g_44(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #288]	@ tmp1610, g_44(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #284]	@ tmp1610, g_44(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #304]	@ tmp1610, g_44(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #292]	@ tmp1610, g_44(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r3, [fp, #300]	@ tmp1610, g_44(D)->notice
@ src/game/guide_rules.h:294:             g->trip_region=REGION_COUNT+1;
	mov	r3, #13	@ tmp2937,
	str	r3, [fp, #212]	@ tmp2937, g_44(D)->trip_region
@ src/game/guide_rules.h:296:             g->phase=OVERWORLD;
	mov	r3, #7	@ tmp2938,
@ src/game/guide_rules.h:295:             g->notice=MAP_NOTICE_ARRIVAL;
	str	r1, [fp, #300]	@ tmp1608, g_44(D)->notice
@ src/game/guide_rules.h:296:             g->phase=OVERWORLD;
	str	r3, [fp, #4]	@ tmp2938, g_44(D)->phase
	b	.L1382		@
.L1481:
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	tst	r4, #128	@ keys,
	beq	.L1483		@,
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	ldr	r2, [fp, #12]	@ _126, g_44(D)->selection
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	cmp	r2, #2	@ _126,
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	ldrne	r3, [fp, #12]	@ _127, g_44(D)->selection
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	addne	r3, r3, #1	@ _120, _127,
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	str	r3, [fp, #12]	@ _120, g_44(D)->selection
@ src/game/rules.c:457:     else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
	mov	r3, #0	@ tmp2397,
	str	r3, [fp, #40]	@ tmp2397, g_44(D)->message
	b	.L1382		@
.L1532:
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	mov	r0, #0	@ _461,
	b	.L1137		@
.L1216:
@ src/game/campaign.h:189:     g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
	mov	r3, #0	@ tmp1880,
	str	r3, [fp, #236]	@ tmp1880, g_44(D)->cheat_step
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	ldr	r3, [fp, #4]	@ _596, g_44(D)->phase
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	cmp	r3, #0	@ _596,
	bne	.L1218		@,
@ src/game/campaign.h:396:     if (keys & (KEY_UP|KEY_DOWN)) {
	tst	r4, #192	@ keys,
	bne	.L1235		@,
.L1236:
@ src/game/campaign.h:401:     if (keys & (KEY_A|KEY_START)) {
	ands	r3, r4, #9	@ _823, keys,
	beq	.L1237		@,
@ src/game/campaign.h:402:         if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
	ldr	r3, [fp, #388]	@ _824, g_44(D)->menu_row
@ src/game/campaign.h:402:         if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
	cmp	r3, #0	@ _824,
@ src/game/campaign.h:402:         if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
	moveq	r2, #11	@ tmp1885,
	streq	r2, [fp, #4]	@ tmp1885, g_44(D)->phase
@ src/game/campaign.h:402:         if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
	streq	r3, [fp, #308]	@ _824, g_44(D)->wardrobe_row
@ src/game/campaign.h:402:         if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
	beq	.L1382		@,
@ src/game/campaign.h:403:         else if (g->menu_row==1) { /* load game: open the pause menu's load page */
	ldr	r3, [fp, #388]	@ _825, g_44(D)->menu_row
@ src/game/campaign.h:403:         else if (g->menu_row==1) { /* load game: open the pause menu's load page */
	cmp	r3, #1	@ _825,
	beq	.L2080		@,
@ src/game/campaign.h:405:         } else if (g->menu_row==3) {
	ldr	r3, [fp, #388]	@ _826, g_44(D)->menu_row
@ src/game/campaign.h:405:         } else if (g->menu_row==3) {
	cmp	r3, #3	@ _826,
	beq	.L2081		@,
@ src/game/campaign.h:416:             if (!g->about_gift) {
	ldr	r3, [fp, #628]	@ _828, g_44(D)->about_gift
@ src/game/campaign.h:416:             if (!g->about_gift) {
	cmp	r3, #0	@ _828,
@ src/game/campaign.h:424:             g->phase = ABOUT;
	movne	r3, #17	@ tmp1898,
	strne	r3, [fp, #4]	@ tmp1898, g_44(D)->phase
@ src/game/campaign.h:416:             if (!g->about_gift) {
	bne	.L1382		@,
@ src/game/campaign.h:417:                 g->about_gift = 1;
	mov	r3, #1	@ tmp1894,
@ src/game/campaign.h:420:                 g->phase = REWARD_ANIM;
	mov	r1, #18	@ tmp1897,
@ src/game/campaign.h:418:                 g->focus_ticks = REWARD_TICKS;
	mov	r2, #24	@ tmp1895,
@ src/game/campaign.h:417:                 g->about_gift = 1;
	str	r3, [fp, #628]	@ tmp1894, g_44(D)->about_gift
@ src/game/campaign.h:421:                 sound(g,FX_GIFT);
	mov	r0, fp	@, g
@ src/game/campaign.h:418:                 g->focus_ticks = REWARD_TICKS;
	str	r2, [fp, #60]	@ tmp1895, g_44(D)->focus_ticks
@ src/game/campaign.h:419:                 g->reward_return = 1;
	str	r3, [fp, #644]	@ tmp1894, g_44(D)->reward_return
@ src/game/campaign.h:420:                 g->phase = REWARD_ANIM;
	str	r1, [fp, #4]	@ tmp1897, g_44(D)->phase
@ src/game/campaign.h:421:                 sound(g,FX_GIFT);
	bl	sound		@
@ src/game/campaign.h:422:                 return 1;
	b	.L1382		@
.L2049:
@ src/game/campaign.h:437:     if (keys & (KEY_LEFT|KEY_RIGHT)) {
	tst	r4, #48	@ keys,
	bne	.L2082		@,
@ src/game/campaign.h:442:     if (keys & KEY_B) { sea_finish_session(g); return 1; }
	ands	r2, r4, #2	@ i, keys,
	bne	.L2083		@,
@ src/game/campaign.h:443:     if (keys & KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
@ src/game/campaign.h:445:         unsigned best = SEA_FLOCK;
	mov	r3, #6	@ best,
	str	r3, [sp, #20]	@ best, %sfp
@ src/game/campaign.h:446:         uint32_t best_d = 0xffffffffu;
	mvn	r3, #0	@ best_d,
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	str	r6, [sp, #68]	@ stage, %sfp
@ src/game/campaign.h:447:         for (unsigned i=0;i<SEA_FLOCK;i++) {
	mov	r1, r2	@ i, i
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	mov	r6, r2	@ i, i
@ src/game/campaign.h:446:         uint32_t best_d = 0xffffffffu;
	str	r3, [sp, #36]	@ best_d, %sfp
@ src/game/campaign.h:444:         int32_t cx = SEA_CENTER_X+g->sea_pan;
	ldr	r3, [fp, #624]	@ _516, g_44(D)->sea_pan
@ src/game/campaign.h:444:         int32_t cx = SEA_CENTER_X+g->sea_pan;
	add	r3, r3, #120	@ cx, _516,
	str	r3, [sp, #44]	@ cx, %sfp
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	str	r2, [sp, #48]	@ i, %sfp
	str	r8, [sp, #52]	@ map, %sfp
	str	r5, [sp, #56]	@ old_event, %sfp
	str	r10, [sp, #60]	@ flush, %sfp
	str	r9, [sp, #64]	@ misses, %sfp
	str	r7, [sp, #72]	@ assist, %sfp
	str	r4, [sp, #76]	@ keys, %sfp
.L1172:
@ src/game/campaign.h:448:             if (g->flock[i].state!=SEA_MARK || !sea_bird_visible(g,i)) continue;
	add	r3, r6, r6, lsl #1	@ tmp1632, i, i,
	add	r3, fp, r3, lsl #3	@ tmp1634, g, tmp1632,
	ldr	r2, [r3, #500]	@ _519, g_44(D)->flock[i_2263].state
@ src/game/campaign.h:448:             if (g->flock[i].state!=SEA_MARK || !sea_bird_visible(g,i)) continue;
	cmp	r2, #0	@ _519,
@ src/game/campaign.h:448:             if (g->flock[i].state!=SEA_MARK || !sea_bird_visible(g,i)) continue;
	lsl	r8, r6, #1	@ tmp2523, i,
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	add	r9, r6, #1	@ _1535, i,
@ src/game/campaign.h:448:             if (g->flock[i].state!=SEA_MARK || !sea_bird_visible(g,i)) continue;
	bne	.L1157		@,
@ src/game/sea_geometry.h:66:     int scale=sea_sprite_scale(g,g->flock[i].size),r=sea_radius(g);
	ldr	r1, [r3, #488]	@ _540, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].size
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	ldr	r2, [fp, #432]	@ _543, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	add	r1, r1, #1	@ _542, _540,
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	cmp	r2, #0	@ _543,
	moveq	r0, r1	@, scale, _542
	addne	r0, r1, #1	@,, scale, _542
@ src/game/sea_geometry.h:54:     return scale>3?3:scale;
	cmp	r0, #3	@ scale,
	movlt	r4, r0	@ _547, scale
	movge	r4, #3	@ _547,
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	ldr	ip, [fp, #432]	@ _548, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:67:     int cx=SEA_CENTER_X+g->sea_pan;
	ldr	r7, [fp, #624]	@ _549, MEM[(const volatile struct GameState *)g_44(D)].sea_pan
@ src/game/sea_geometry.h:68:     int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
	ldr	r1, [r3, #480]	@ _551, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].x
@ src/game/sea_geometry.h:57:     int cx=SEA_CENTER_X+g->sea_pan;
	ldr	r3, [fp, #624]	@ _553, MEM[(const volatile struct GameState *)g_44(D)].sea_pan
@ src/game/sea_geometry.h:58:     return cx+(x-cx)*(g->scope?SEA_ZOOM:1);
	ldr	r2, [fp, #432]	@ _556, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	cmp	ip, #0	@ _548,
	moveq	r5, #48	@ iftmp.42_611,
	movne	r5, #34	@ iftmp.42_611,
@ src/game/sea_geometry.h:58:     return cx+(x-cx)*(g->scope?SEA_ZOOM:1);
	cmp	r2, #0	@ _556,
@ src/game/sea_geometry.h:57:     int cx=SEA_CENTER_X+g->sea_pan;
	addne	r3, r3, #120	@ cx, _553,
@ src/game/sea_geometry.h:68:     int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
	asr	r1, r1, #4	@ _552, _551,
@ src/game/sea_geometry.h:58:     return cx+(x-cx)*(g->scope?SEA_ZOOM:1);
	subne	r1, r1, r3	@ _555, _552, cx
@ src/game/sea_geometry.h:58:     return cx+(x-cx)*(g->scope?SEA_ZOOM:1);
	addne	r1, r3, r1, lsl #1	@ _552, cx, _555,
@ src/game/sea_geometry.h:69:     int py=sea_project_y(g,g->flock[i].y)-4*scale;
	add	r3, r8, r6	@ tmp1662, tmp2523, i
	add	r3, fp, r3, lsl #3	@ tmp1664, g, tmp1662,
	ldr	ip, [r3, #484]	@ prephitmp_370, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].y
@ src/game/sea_geometry.h:61:     return SEA_CENTER_Y+(y-SEA_CENTER_Y)*(g->scope?SEA_ZOOM:1);
	ldr	r3, [fp, #432]	@ _565, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:61:     return SEA_CENTER_Y+(y-SEA_CENTER_Y)*(g->scope?SEA_ZOOM:1);
	cmp	r3, #0	@ _565,
@ src/game/sea_geometry.h:61:     return SEA_CENTER_Y+(y-SEA_CENTER_Y)*(g->scope?SEA_ZOOM:1);
	lslne	ip, ip, #1	@ _532, prephitmp_370,
@ src/game/sea_geometry.h:68:     int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
	rsb	r3, r4, r4, lsl #4	@ _560, _547, _547,
@ src/game/sea_geometry.h:61:     return SEA_CENTER_Y+(y-SEA_CENTER_Y)*(g->scope?SEA_ZOOM:1);
	subne	ip, ip, #80	@ prephitmp_370, _532,
@ src/game/sea_geometry.h:68:     int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
	add	r3, r3, r3, lsr #31	@ tmp1658, _560, _560,
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	cmp	r6, #5	@ i,
@ src/game/sea_geometry.h:68:     int px=sea_project_x(g,g->flock[i].x>>4)-(15*scale)/2;
	sub	r1, r1, r3, asr #1	@ px, _552, tmp1658,
@ src/game/sea_geometry.h:69:     int py=sea_project_y(g,g->flock[i].y)-4*scale;
	sub	ip, ip, r4, lsl #2	@ py, prephitmp_370, _547,
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	beq	.L1161		@,
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	add	lr, r8, r6	@ tmp2530, tmp2523, i
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	mov	r3, r9	@ j, _1535
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	str	r0, [sp, #12]	@ scale, %sfp
	add	lr, fp, lr, lsl #3	@ tmp2532, g, tmp2530,
	b	.L1164		@
.L1162:
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	cmp	r3, #6	@ j,
	beq	.L2084		@,
.L1164:
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	add	r2, r3, r3, lsl #1	@ tmp1671, j, j,
	add	r2, fp, r2, lsl #3	@ tmp1673, g, tmp1671,
	ldr	r0, [r2, #500]	@ _573, MEM[(const volatile struct GameState *)g_44(D)].flock[j_2250].state
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	cmp	r0, #2	@ _573,
@ src/game/sea_geometry.h:70:     for(unsigned j=i+1;j<SEA_FLOCK;j++) {
	add	r3, r3, #1	@ j, j,
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	beq	.L1162		@,
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	ldr	r10, [r2, #496]	@ _574, MEM[(const volatile struct GameState *)g_44(D)].flock[j_2250].species
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	ldr	r0, [lr, #496]	@ _575, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].species
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	cmp	r10, r0	@ _574, _575
	bne	.L1162		@,
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	ldr	r10, [r2, #480]	@ _576, MEM[(const volatile struct GameState *)g_44(D)].flock[j_2250].x
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	ldr	r0, [lr, #480]	@ _578, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].x
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	asr	r0, r0, #4	@ _579, _578,
@ src/game/sea_geometry.h:71:         if(g->flock[j].state!=SEA_GONE && g->flock[j].species==g->flock[i].species &&
	cmp	r0, r10, asr #4	@ _579, _576,
	bne	.L1162		@,
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	ldr	r10, [r2, #484]	@ _580, MEM[(const volatile struct GameState *)g_44(D)].flock[j_2250].y
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	ldr	r0, [lr, #484]	@ _581, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].y
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	cmp	r10, r0	@ _580, _581
	bne	.L1162		@,
@ src/game/sea_geometry.h:73:            sea_sprite_scale(g,g->flock[j].size)==scale)return 0;
	ldr	r2, [r2, #488]	@ _582, MEM[(const volatile struct GameState *)g_44(D)].flock[j_2250].size
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	ldr	r0, [fp, #432]	@ _585, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	add	r2, r2, #1	@ _584, _582,
@ src/game/sea_geometry.h:53:     int scale=(int)size+1+(g->scope?1:0);
	cmp	r0, #0	@ _585,
	addne	r2, r2, #1	@,, scale_588, _584
@ src/game/sea_geometry.h:54:     return scale>3?3:scale;
	cmp	r2, #3	@ scale_588,
	movge	r2, #3	@ scale_588,
@ src/game/sea_geometry.h:72:            (g->flock[j].x>>4)==(g->flock[i].x>>4) && g->flock[j].y==g->flock[i].y &&
	cmp	r4, r2	@ _547, scale_588
	bne	.L1162		@,
.L1163:
	mov	r6, r9	@ i, _1535
	b	.L1172		@
.L1167:
@ src/game/campaign.h:449:             int32_t px=g->flock[i].x>>4, dx=px-cx;
	add	r6, sp, #28	@,,
	ldm	r6, {r6, r8}	@,,
	add	r3, r8, r6	@ tmp2502, tmp2523, i
	add	r3, fp, r3, lsl #3	@ tmp2504, g, tmp2502,
	ldr	r1, [r3, #480]	@ _521, g_44(D)->flock[i_2263].x
@ src/game/campaign.h:450:             int32_t dy=(int32_t)g->flock[i].y-SEA_CENTER_Y;
	ldr	r2, [r3, #484]	@ _524, g_44(D)->flock[i_2263].y
@ src/game/campaign.h:449:             int32_t px=g->flock[i].x>>4, dx=px-cx;
	ldr	r3, [sp, #44]	@ cx, %sfp
@ src/game/campaign.h:450:             int32_t dy=(int32_t)g->flock[i].y-SEA_CENTER_Y;
	sub	r2, r2, #80	@ dy, _524,
@ src/game/campaign.h:449:             int32_t px=g->flock[i].x>>4, dx=px-cx;
	rsb	r3, r3, r1, asr #4	@ dx, cx, _521,
@ src/game/campaign.h:451:             uint32_t d=(uint32_t)(dx*dx+dy*dy);
	mov	r1, r2	@ _527, dy
	mul	r1, r2, r1	@ _527, dy, _527
	mov	r2, r1	@ _527, _527
@ src/game/campaign.h:451:             uint32_t d=(uint32_t)(dx*dx+dy*dy);
	mov	r1, r3	@ d, dx
	mla	r1, r3, r1, r2	@ d, dx, d, _527
@ src/game/campaign.h:452:             if (d<=best_d) { best_d=d; best=i; }
	ldr	r2, [sp, #36]	@ best_d, %sfp
	cmp	r1, r2	@ d, best_d
@ src/game/campaign.h:451:             uint32_t d=(uint32_t)(dx*dx+dy*dy);
	mov	r3, r1	@ d, d
@ src/game/campaign.h:452:             if (d<=best_d) { best_d=d; best=i; }
	ldr	r1, [sp, #20]	@ best, %sfp
	movhi	r3, r2	@ best_d, best_d
	movls	r1, r6	@ best, i
@ src/game/campaign.h:449:             int32_t px=g->flock[i].x>>4, dx=px-cx;
	ldr	r9, [sp, #24]	@ _1535, %sfp
@ src/game/campaign.h:452:             if (d<=best_d) { best_d=d; best=i; }
	str	r1, [sp, #20]	@ best, %sfp
	str	r3, [sp, #36]	@ best_d, %sfp
.L1157:
@ src/game/campaign.h:447:         for (unsigned i=0;i<SEA_FLOCK;i++) {
	cmp	r9, #6	@ _1535,
	bne	.L1163		@,
@ src/game/campaign.h:454:         if (best<SEA_FLOCK) {
	ldr	r3, [sp, #20]	@ best, %sfp
	add	r2, sp, #48	@,,
	add	r5, sp, #56	@,,
	add	r6, sp, #68	@,,
	cmp	r3, #5	@ best,
	ldm	r2, {r2, r8}	@,,
	ldm	r5, {r5, r10}	@,,
	ldr	r9, [sp, #64]	@ misses, %sfp
	ldm	r6, {r6, r7}	@,,
	ldr	r4, [sp, #76]	@ keys, %sfp
	bhi	.L1382		@,
@ src/game/campaign.h:455:             g->flock[best].state=SEA_TALLIED;
	mov	r3, #24	@ tmp1739,
	str	r2, [sp, #16]	@ i, %sfp
@ src/game/campaign.h:459:             deck_mark(g,best);
	ldr	r2, [sp, #20]	@ best, %sfp
	mov	r1, r2	@, best
@ src/game/campaign.h:455:             g->flock[best].state=SEA_TALLIED;
	mla	r2, r3, r2, fp	@ tmp1740, tmp1739, tmp1740, g
	mov	r3, r2	@ tmp1740, tmp1740
	mov	r2, #1	@ tmp2953,
@ src/game/campaign.h:457:             g->sea_mark_ticks=150;
	mov	ip, #150	@ tmp1743,
@ src/game/campaign.h:455:             g->flock[best].state=SEA_TALLIED;
	str	r2, [r3, #500]	@ tmp2953, g_44(D)->flock[best_538].state
@ src/game/campaign.h:456:             g->sea_count++;
	ldr	lr, [fp, #444]	@ _533, g_44(D)->sea_count
@ src/game/campaign.h:456:             g->sea_count++;
	add	lr, lr, r2	@ _534, _533,
	str	lr, [fp, #444]	@ _534, g_44(D)->sea_count
@ src/game/campaign.h:457:             g->sea_mark_ticks=150;
	str	ip, [fp, #456]	@ tmp1743, g_44(D)->sea_mark_ticks
@ src/game/campaign.h:458:             g->sea_mark_id=g->flock[best].species;
	ldr	ip, [r3, #496]	@ _535, g_44(D)->flock[best_538].species
@ src/game/campaign.h:459:             deck_mark(g,best);
	mov	r0, fp	@, g
@ src/game/campaign.h:458:             g->sea_mark_id=g->flock[best].species;
	str	ip, [fp, #460]	@ _535, g_44(D)->sea_mark_id
@ src/game/campaign.h:458:             g->sea_mark_id=g->flock[best].species;
	str	r3, [sp, #12]	@ tmp1740, %sfp
@ src/game/campaign.h:459:             deck_mark(g,best);
	bl	deck_mark		@
@ src/game/rules.c:179:     int first=!(g->region_seen[g->region]&bit);
	mov	r2, #1	@ tmp2954,
@ src/game/campaign.h:460:             sea_record(g,g->flock[best].species);
	ldr	r3, [sp, #12]	@ tmp1740, %sfp
@ src/game/rules.c:118:     return table[id-30];
	ldr	r1, .L2153+8	@ tmp1752,
@ src/game/campaign.h:460:             sea_record(g,g->flock[best].species);
	ldr	r3, [r3, #496]	@ _536, g_44(D)->flock[best_538].species
@ src/game/rules.c:118:     return table[id-30];
	add	r1, r1, r3	@ tmp1753, tmp1752, _536
	ldrb	ip, [r1, #1850]	@ zero_extendqisi2	@ _620, table[_618]
@ src/game/rules.c:179:     int first=!(g->region_seen[g->region]&bit);
	ldr	r1, [fp, #124]	@ _622, g_44(D)->region
@ src/game/rules.c:179:     int first=!(g->region_seen[g->region]&bit);
	add	r1, r1, #38	@ tmp1756, _622,
	ldr	r1, [fp, r1, lsl #2]	@ _623, g_44(D)->region_seen[_622]
@ src/game/rules.c:179:     int first=!(g->region_seen[g->region]&bit);
	and	lr, r1, r2, lsl ip	@ _624, _623, tmp2954,
@ src/game/rules.c:180:     g->seen|=bit;
	ldr	r1, [fp, #32]	@ _625, g_44(D)->seen
@ src/game/rules.c:180:     g->seen|=bit;
	orr	r1, r1, r2, lsl ip	@ _626, _625, tmp2955,
	str	r1, [fp, #32]	@ _626, g_44(D)->seen
@ src/game/rules.c:181:     g->region_seen[g->region]|=bit;
	ldr	r1, [fp, #124]	@ _627, g_44(D)->region
	add	r1, fp, r1, lsl #2	@ _1053, g, _627,
@ src/game/rules.c:181:     g->region_seen[g->region]|=bit;
	ldr	r0, [r1, #152]	@ _628, MEM <volatile uint32_t> [(volatile struct GameState *)_1053 + 152B]
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	cmp	r3, #31	@ _536,
@ src/game/rules.c:181:     g->region_seen[g->region]|=bit;
	orr	r0, r0, r2, lsl ip	@ _629, _628, tmp2956,
	str	r0, [r1, #152]	@ _629, MEM <volatile uint32_t> [(volatile struct GameState *)_1053 + 152B]
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	movls	r0, #1	@ tmp2957,
@ src/game/rules.c:183:     else g->atlas_high|=1u<<(species-32);
	movhi	r0, #1	@ tmp2958,
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	ldrls	r1, [fp, #144]	@ _630, g_44(D)->atlas_seen
@ src/game/rules.c:183:     else g->atlas_high|=1u<<(species-32);
	ldrhi	r1, [fp, #680]	@ _633, g_44(D)->atlas_high
@ src/game/rules.c:183:     else g->atlas_high|=1u<<(species-32);
	subhi	r3, r3, #32	@ _634, _536,
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	orrls	r3, r1, r0, lsl r3	@ _632, _630, tmp2957,
@ src/game/rules.c:183:     else g->atlas_high|=1u<<(species-32);
	orrhi	r3, r1, r0, lsl r3	@ _636, _633, tmp2958,
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	strls	r3, [fp, #144]	@ _632, g_44(D)->atlas_seen
@ src/game/rules.c:183:     else g->atlas_high|=1u<<(species-32);
	strhi	r3, [fp, #680]	@ _636, g_44(D)->atlas_high
@ src/game/rules.c:184:     g->observations++;
	ldr	r3, [fp, #36]	@ _637, g_44(D)->observations
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	cmp	lr, #0	@ _624,
@ src/game/rules.c:184:     g->observations++;
	add	r3, r3, #1	@ _638, _637,
@ src/game/rules.c:182:     if(species<32)g->atlas_seen|=1u<<species;
	ldr	r2, [sp, #16]	@ i, %sfp
@ src/game/rules.c:184:     g->observations++;
	str	r3, [fp, #36]	@ _638, g_44(D)->observations
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	bne	.L2085		@,
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	ldr	r1, [fp, #468]	@ _1574, g_44(D)->sea_route
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	ldr	r3, [fp, #28]	@ _766, g_44(D)->score
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	add	r3, r3, #8	@ _2268, _766,
	cmp	r1, #0	@ _1574,
	addeq	r3, r3, #1	@,, _978, _2268
@ src/game/rules.c:186:     sound(g,first?FX_GOLD:FX_SHUTTER);
	mov	r0, #10	@ iftmp.121_645,
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	str	r3, [fp, #28]	@ _978, g_44(D)->score
.L1512:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	mov	r1, #0	@ i,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _653, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _654, _653,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _655, _654,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, r0	@ _656, _655, iftmp.121_645
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _656, g_44(D)->sound_event
.L1179:
	add	r3, fp, r1, lsl #2	@ _1093, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r0, [r3, #664]	@ _658, MEM <volatile uint32_t> [(volatile struct GameState *)_1093 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r0, #0	@ _658,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r1, r1, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2086		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #4	@ i,
	bne	.L1179		@,
.L1178:
@ src/game/rules.c:187:     unsigned previous=g->badges;
	ldr	r3, [fp, #228]	@ previous, g_44(D)->badges
@ src/game/rules.c:188:     atlas_badges(g);
	mov	r0, fp	@, g
	str	r2, [sp, #16]	@ i, %sfp
@ src/game/rules.c:187:     unsigned previous=g->badges;
	str	r3, [sp, #12]	@ previous, %sfp
@ src/game/rules.c:188:     atlas_badges(g);
	bl	atlas_badges		@
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	ldr	r1, .L2153+20	@ tmp1766,
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	ldr	r0, [fp, #200]	@ _647, g_44(D)->region_seen[12]
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	cmp	r0, r1	@ _647, tmp1766
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	ldreq	r1, [fp, #228]	@ _648, g_44(D)->badges
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	orreq	r1, r1, #131072	@ _649, _648,
	streq	r1, [fp, #228]	@ _649, g_44(D)->badges
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	ldr	r3, [sp, #12]	@ previous, %sfp
@ src/game/rules.c:190:     badge_banner_set(g,g->badges & ~previous);
	ldr	r1, [fp, #228]	@ _650, g_44(D)->badges
@ src/game/rules.c:170:     if (!earned) return;
	bics	r1, r1, r3	@ _652, _650, previous
@ src/game/rules.c:189:     if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
	ldr	r2, [sp, #16]	@ i, %sfp
@ src/game/rules.c:170:     if (!earned) return;
	beq	.L1382		@,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	tst	r1, #131072	@ _652,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	mov	r3, #17	@ i,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	bne	.L1182		@,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	mov	r0, #1	@ tmp2529,
	b	.L1185		@
.L1183:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	ands	ip, r1, r0, lsl r3	@, tmp2591, _652, tmp2529,
	bne	.L1182		@,
.L1185:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	subs	r3, r3, #1	@ i, i,
	bcs	.L1183		@,
.L1184:
@ src/game/rules.c:172:     g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
	mov	r3, #180	@ tmp1772,
	str	r3, [fp, #268]	@ tmp1772, g_44(D)->badge_banner_ticks
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _667, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _668, _667,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _669, _668,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, #11	@ _670, _669,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _670, g_44(D)->sound_event
.L1188:
	add	r3, fp, r2, lsl #2	@ _1443, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _672, MEM <volatile uint32_t> [(volatile struct GameState *)_1443 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _672,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2087		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1188		@,
.L1187:
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	ldr	r3, [fp, #632]	@ _665, g_44(D)->badge_ping
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	add	r3, r3, #1	@ _666, _665,
	str	r3, [fp, #632]	@ _666, g_44(D)->badge_ping
	b	.L1382		@
.L2050:
@ src/game/campaign.h:366:     if (keys & KEY_B) { g->phase = PLAY; return 1; }
	tst	r4, #2	@ keys,
@ src/game/campaign.h:366:     if (keys & KEY_B) { g->phase = PLAY; return 1; }
	movne	r3, #1	@ tmp1777,
	strne	r3, [fp, #4]	@ tmp1777, g_44(D)->phase
@ src/game/campaign.h:366:     if (keys & KEY_B) { g->phase = PLAY; return 1; }
	bne	.L1382		@,
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	tst	r4, #32	@ keys,
	bne	.L2088		@,
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	tst	r4, #16	@ keys,
	bne	.L2089		@,
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	tst	r4, #64	@ keys,
	bne	.L2090		@,
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	ands	r3, r4, #128	@ i, keys,
	str	r3, [sp, #12]	@ i, %sfp
	bne	.L2091		@,
@ src/game/campaign.h:373:     if (keys & (KEY_A|KEY_START)) {
	tst	r4, #9	@ keys,
	beq	.L1370		@,
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r3, [fp, #100]	@ _721, MEM[(const volatile struct GameState *)g_44(D)].bird_x
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [fp, #108]	@ _722, MEM[(const volatile struct GameState *)g_44(D)].camera_x
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r3, r3, r2	@ dx, _721, _722
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	add	r2, r3, #80	@ _728, dx,
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	cmp	r2, #160	@ _728,
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r2, [fp, #104]	@ _724, MEM[(const volatile struct GameState *)g_44(D)].bird_y
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	ldr	r0, [fp, #112]	@ _725, MEM[(const volatile struct GameState *)g_44(D)].camera_y
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	bhi	.L1382		@,
@ src/game/field_activity.h:44:     int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
	sub	r2, r2, r0	@ dy, _724, _725
@ src/game/field_activity.h:45:     if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
	add	r0, r2, #52	@ _730, dy,
	cmp	r0, #92	@ _730,
	bhi	.L1382		@,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	add	r2, r2, #6	@ near_y, dy,
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	r0, r2	@ _736, near_y
	mul	r0, r2, r0	@ _736, near_y, _736
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	cmp	r3, #0	@ dx,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	addlt	r3, r3, #34	@ iftmp.49_734, dx,
@ src/game/field_activity.h:46:     int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
	subge	r3, r3, #34	@ iftmp.49_734, dx,
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	r2, r0	@ _736, _736
@ src/game/field_activity.h:47:     return near_x*near_x+near_y*near_y<=46*46;
	mov	r0, r3	@ _737, iftmp.49_734
	mla	r0, r3, r0, r2	@ _737, iftmp.49_734, _737, _736
@ src/game/campaign.h:374:         if(!field_search_visible(g)) return 1;
	ldr	r2, .L2153+4	@ tmp1791,
	cmp	r0, r2	@ _737, tmp1791
	bgt	.L1382		@,
@ src/game/campaign.h:375:         unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r3, [fp, #124]	@ _702, g_44(D)->region
@ src/game/campaign.h:375:         unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [fp, #8]	@ _703, g_44(D)->habitat
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp1795, _702, _702,
	add	r2, r2, r2, lsl #1	@ tmp1798, _703, _703,
	add	r3, r3, r2	@ tmp1799, tmp1795, tmp1798
	ldr	r2, .L2153+8	@ tmp1792,
@ src/game/campaign.h:376:         int burst=(keys&KEY_START) && birds[id].cost>1;
	cmp	r1, #0	@ _2267,
@ src/game/campaign.h:375:         unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r1, [fp, #12]	@ _705, g_44(D)->selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r2, r3	@ tmp1800, tmp1792, tmp1799
	add	r3, r3, r1	@ tmp1801, tmp1800, _705
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _708, visits[_702][_706]
@ src/game/campaign.h:376:         int burst=(keys&KEY_START) && birds[id].cost>1;
	beq	.L1197		@,
@ src/game/campaign.h:376:         int burst=(keys&KEY_START) && birds[id].cost>1;
	mov	r1, #24	@ tmp1806,
	mla	r2, r1, r3, r2	@ tmp1807, tmp1806, _708, tmp1807
@ src/game/campaign.h:376:         int burst=(keys&KEY_START) && birds[id].cost>1;
	ldr	r3, [r2, #412]	@ birds[_708].cost, birds[_708].cost
	cmp	r3, #1	@ birds[_708].cost,
	bls	.L1197		@,
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	ldr	r2, [fp, #240]	@ i, g_44(D)->assist
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	cmp	r2, #0	@ i,
	str	r2, [sp, #16]	@ i, %sfp
	bne	.L1198		@,
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	mov	r0, fp	@, g
	bl	rules_cost		@
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	ldr	r1, [fp, #16]	@ _714, g_44(D)->energy
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	add	r3, r0, #1	@ _713, tmp2561,
@ src/game/campaign.h:377:         if(burst && !g->assist && rules_cost(g)+1>g->energy) {
	cmp	r3, r1	@ _713, _714
	ldr	r2, [sp, #16]	@ i, %sfp
	bhi	.L2092		@,
.L1198:
@ src/game/campaign.h:382:         g->trail_solved=g->trail_mode;
	ldr	r3, [fp, #764]	@ _377, g_44(D)->trail_mode
@ src/game/campaign.h:383:         rules_watch_attempt(g);
	mov	r0, fp	@, g
@ src/game/campaign.h:382:         g->trail_solved=g->trail_mode;
	str	r3, [fp, #768]	@ _377, g_44(D)->trail_solved
@ src/game/campaign.h:383:         rules_watch_attempt(g);
	bl	rules_watch_attempt		@
@ src/game/campaign.h:385:             g->focus_stage=2;
	mov	r3, #2	@ tmp2498,
@ src/game/campaign.h:386:             g->follow_left=campaign_follow_time(g);
	mov	r0, fp	@, g
@ src/game/campaign.h:385:             g->focus_stage=2;
	str	r3, [fp, #76]	@ tmp2498, g_44(D)->focus_stage
@ src/game/campaign.h:386:             g->follow_left=campaign_follow_time(g);
	bl	campaign_follow_time		@
@ src/game/campaign.h:386:             g->follow_left=campaign_follow_time(g);
	str	r0, [fp, #80]	@ _717, g_44(D)->follow_left
@ src/game/campaign.h:387:             g->focus_pos=rules_focus_start(g)-6;
	mov	r0, fp	@, g
	bl	rules_focus_start		@
@ src/game/campaign.h:387:             g->focus_pos=rules_focus_start(g)-6;
	sub	r3, r0, #6	@ _719, tmp2587,
@ src/game/campaign.h:387:             g->focus_pos=rules_focus_start(g)-6;
	str	r3, [fp, #64]	@ _719, g_44(D)->focus_pos
.L1513:
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _749, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _750, _749,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _751, _750,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, #8	@ _752, _751,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _752, g_44(D)->sound_event
	ldr	r2, [sp, #12]	@ i, %sfp
.L1202:
	add	r3, fp, r2, lsl #2	@ _89, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _754, MEM <volatile uint32_t> [(volatile struct GameState *)_89 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _754,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2093		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1202		@,
	b	.L1382		@
.L1095:
@ src/game/expedition.h:24:     else if(keys&KEY_START) {
	cmp	r1, #0	@ _2267,
	beq	.L1096		@,
@ src/game/expedition.h:25:         if(rules_count(g->squad_draft&g->crew)==SEA_CREW) {
	ldr	r3, [fp, #728]	@ _346, g_44(D)->squad_draft
@ src/game/expedition.h:25:         if(rules_count(g->squad_draft&g->crew)==SEA_CREW) {
	ldr	r2, [fp, #420]	@ _347, g_44(D)->crew
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	ands	r3, r3, r2	@ bits, _346, _347
	beq	.L1097		@,
@ src/game/rules.c:6:     uint32_t n=0;
	mov	r2, r0	@ n, i
.L1098:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r1, r3, #1	@ _350, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r2, r2, r1	@ n, n, _350
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1098		@,
@ src/game/expedition.h:25:         if(rules_count(g->squad_draft&g->crew)==SEA_CREW) {
	cmp	r2, #4	@ n,
	bne	.L1097		@,
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	mov	r1, #14	@ tmp1556,
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	ldr	r2, [fp, #728]	@ _354, g_44(D)->squad_draft
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	ldr	r0, [fp, #420]	@ _355, g_44(D)->crew
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	and	r2, r2, r0	@ _356, _354, _355
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	str	r2, [fp, #696]	@ _356, g_44(D)->squad
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	str	r1, [fp, #4]	@ tmp1556, g_44(D)->phase
@ src/game/expedition.h:26:             g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
	str	r3, [fp, #724]	@ bits, g_44(D)->crew_cursor
	b	.L1382		@
.L2154:
	.align	2
.L2153:
	.word	258
	.word	2116
	.word	.LANCHOR0
	.word	.L1422
	.word	4095
	.word	511
	.word	-1431655765
	.word	267
	.word	.L1268
.L2069:
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	ldr	r1, [fp, #64]	@ _94, g_44(D)->focus_pos
	str	r0, [sp, #20]	@ lo, %sfp
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	mov	r0, fp	@, g
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	str	r1, [sp, #16]	@ _94, %sfp
	str	r3, [sp, #24]	@ iftmp.157_1350, %sfp
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	bl	rules_focus_width		@
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	ldr	r2, [sp, #20]	@ lo, %sfp
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	ldr	r1, [sp, #16]	@ _94, %sfp
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	add	r2, r2, r0	@ _96, lo, tmp2573
@ src/game/rules.c:440:         if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
	cmp	r1, r2	@ _94, _96
	bcs	.L1396		@,
@ src/game/rules.c:441:             id=g->habitat*3+g->selection;
	ldr	r2, [fp, #8]	@ _97, g_44(D)->habitat
@ src/game/rules.c:441:             id=g->habitat*3+g->selection;
	ldr	r1, [fp, #12]	@ _99, g_44(D)->selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r0, r2, r2, lsl #1	@ tmp2157, _97, _97,
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	ldr	r2, [fp, #124]	@ _101, g_44(D)->region
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	ldr	r3, .L2153+8	@ tmp2520,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, r2, lsl #3	@ tmp2154, _101, _101,
	add	r2, r2, r0	@ tmp2158, tmp2154, tmp2157
	add	r2, r3, r2	@ tmp2159, tmp2520, tmp2158
	add	r2, r2, r1	@ tmp2160, tmp2159, _99
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _103, visits[_101][id_100]
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	add	r2, r2, r2, lsl #1	@ tmp2166, _103, _103,
	add	r2, r3, r2, lsl #3	@ tmp2168, tmp2520, tmp2166,
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	ldr	r2, [r2, #412]	@ birds[_103].cost, birds[_103].cost
	cmp	r2, #1	@ birds[_103].cost,
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	str	r3, [sp, #16]	@ tmp2520, %sfp
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	ldr	r3, [sp, #24]	@ iftmp.157_1350, %sfp
	bls	.L1397		@,
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	ldr	r2, [fp, #76]	@ _105, g_44(D)->focus_stage
@ src/game/rules.c:442:             if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
	cmp	r2, #0	@ _105,
	beq	.L2094		@,
.L1397:
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	mov	r1, #1	@ tmp2176,
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	mov	r0, #7	@ tmp2180,
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	ldr	r2, [fp, #8]	@ _1141, g_44(D)->habitat
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	ldr	ip, [fp, #12]	@ _1143, g_44(D)->selection
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	add	r2, r2, r2, lsl r1	@ _1142, _1141, _1141,
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	add	ip, r2, ip	@ id, _1142, _1143
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	ldr	r2, [fp, #8]	@ _1146, g_44(D)->habitat
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	add	r2, r2, r2, lsl r1	@ _1147, _1146, _1146,
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	lsl	lr, r0, r2	@ mask, tmp2180, _1147
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	lsl	r2, r1, ip	@ bit, tmp2176, id
	str	r2, [sp, #28]	@ bit, %sfp
@ src/game/rules.c:356:     const Bird *b=&birds[region_species(g->region,id)];
	ldr	r2, [fp, #124]	@ _1149, g_44(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r1, [sp, #16]	@ tmp2520, %sfp
	add	r2, r2, r2, lsl #3	@ tmp2184, _1149, _1149,
	add	r2, r1, r2	@ tmp2185, tmp2520, tmp2184
@ src/game/rules.c:357:     if(!(g->seen&mask)) g->score+=3;
	ldr	r1, [fp, #32]	@ _1152, g_44(D)->seen
@ src/game/rules.c:357:     if(!(g->seen&mask)) g->score+=3;
	tst	lr, r1	@ mask, _1152
@ src/game/rules.c:357:     if(!(g->seen&mask)) g->score+=3;
	ldreq	r1, [fp, #28]	@ _1154, g_44(D)->score
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, ip	@ tmp2186, tmp2185, id
@ src/game/rules.c:357:     if(!(g->seen&mask)) g->score+=3;
	addeq	r1, r1, #3	@ _1155, _1154,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _1151, visits[_1149][id_1144]
@ src/game/rules.c:357:     if(!(g->seen&mask)) g->score+=3;
	streq	r1, [fp, #28]	@ _1155, g_44(D)->score
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	mov	r0, fp	@, g
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	str	ip, [sp, #20]	@ id, %sfp
	str	r3, [sp, #32]	@ iftmp.157_1350, %sfp
	str	r2, [sp, #24]	@ _1151, %sfp
@ src/game/rules.c:355:     uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
	str	lr, [sp, #44]	@ mask, %sfp
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	bl	rules_cost		@
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	r1, [fp, #16]	@ _1157, g_44(D)->energy
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	r2, [sp, #24]	@ _1151, %sfp
	ldr	r3, [sp, #16]	@ tmp2520, %sfp
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	sub	r1, r1, r0	@ _1158, _1157, tmp2575
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	add	r2, r2, r2, lsl #1	@ tmp2193, _1151, _1151,
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	str	r1, [fp, #16]	@ _1158, g_44(D)->energy
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	add	r2, r3, r2, lsl #3	@ tmp2195, tmp2520, tmp2193,
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	r1, [fp, #24]	@ _1160, g_44(D)->time
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	ip, [r2, #416]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].points, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].points
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	r0, [r2, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].preferred
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	ldr	r2, [fp, #28]	@ _1165, g_44(D)->score
@ src/game/rules.c:358:     g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
	add	r2, r2, ip	@ _2287, _1165, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].points
	cmp	r0, r1	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1151].preferred, _1160
	addeq	r2, r2, #1	@,, _1166, _2287
	str	r2, [fp, #28]	@ _1166, g_44(D)->score
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	ldr	r1, [fp, #8]	@ _1167, g_44(D)->habitat
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	ldr	r2, [fp, #52]	@ _1168, g_44(D)->location
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	ldr	r3, [sp, #32]	@ iftmp.157_1350, %sfp
	cmp	r1, r2	@ _1167, _1168
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	movne	r2, r3	@ iftmp.152_1172, iftmp.157_1350
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	beq	.L2095		@,
.L1399:
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	str	r2, [fp, #56]	@ iftmp.152_1172, g_44(D)->alert
@ src/game/rules.c:360:     unsigned previous_badges=g->badges;
	ldr	r2, [fp, #228]	@ previous_badges, g_44(D)->badges
	str	r2, [sp, #48]	@ previous_badges, %sfp
@ src/game/rules.c:361:     unsigned energy_before=g->energy;
	ldr	r2, [fp, #16]	@ energy_before, g_44(D)->energy
	str	r2, [sp, #52]	@ energy_before, %sfp
@ src/game/expedition.h:140:     unsigned id=region_species(g->region,slot), bit=1u<<g->region;
	ldr	r2, [fp, #124]	@ _1336, g_44(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r1, [sp, #16]	@ tmp2520, %sfp
	add	r2, r2, r2, lsl #3	@ tmp2212, _1336, _1336,
	add	r2, r1, r2	@ tmp2213, tmp2520, tmp2212
	ldr	r1, [sp, #20]	@ id, %sfp
	add	r2, r2, r1	@ tmp2214, tmp2213, id
	ldrb	r1, [r2, #1336]	@ zero_extendqisi2	@ _1338, visits[_1336][id_1144]
@ src/game/expedition.h:140:     unsigned id=region_species(g->region,slot), bit=1u<<g->region;
	ldr	r2, [fp, #124]	@ _1339, g_44(D)->region
	str	r2, [sp, #40]	@ _1339, %sfp
@ src/game/expedition.h:141:     unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
	ldr	r2, [fp, #92]	@ _1341, g_44(D)->airborne
@ src/game/expedition.h:141:     unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
	cmp	r2, #0	@ _1341,
@ src/game/expedition.h:141:     unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
	movne	r2, #3	@ action,
	strne	r2, [sp, #24]	@ action, %sfp
@ src/game/expedition.h:141:     unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
	beq	.L2096		@,
.L1400:
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
	str	r3, [sp, #36]	@ iftmp.157_1350, %sfp
	str	r1, [sp, #32]	@ _1338, %sfp
	bl	rules_focus_start		@
	str	r0, [sp, #56]	@ tmp2576, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
	bl	rules_focus_width		@
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	ldr	r2, [fp, #72]	@ _1344, g_44(D)->focus_misses
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	add	r1, sp, #32	@,,
	cmp	r2, #0	@ _1344,
	ldm	r1, {r1, r3}	@,,
	bne	.L1401		@,
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	ldr	r2, [sp, #56]	@ _1430, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	sub	r0, r0, #2	@ _1432, _1431,
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	add	r2, r2, r0, lsr #1	@ _1434, _1430, _1432,
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	ldr	r0, [fp, #64]	@ _1345, g_44(D)->focus_pos
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	cmp	r0, r2	@ _1345, _1434
	bcc	.L1401		@,
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	ldr	r0, [fp, #64]	@ _1346, g_44(D)->focus_pos
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	add	r2, r2, #2	@ _1347, _1434,
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	cmp	r0, r2	@ _1346, _1347
	bcs	.L1401		@,
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	mov	r3, #1	@ iftmp.156_1368,
	str	r3, [sp, #32]	@ iftmp.156_1368, %sfp
@ src/game/expedition.h:144:     remember_photo(g,id,pose,gold?3:g->focus_misses?1:2);
	mov	r3, #3	@ iftmp.157_1350,
.L1402:
@ src/game/expedition.h:144:     remember_photo(g,id,pose,gold?3:g->focus_misses?1:2);
	mov	r0, fp	@, g
	ldr	r2, [sp, #24]	@, %sfp
	bl	remember_photo		@
@ src/game/expedition.h:145:     if(g->region>=REGION_COUNT)return;
	ldr	r3, [fp, #124]	@ _1351, g_44(D)->region
@ src/game/expedition.h:145:     if(g->region>=REGION_COUNT)return;
	cmp	r3, #11	@ _1351,
	bhi	.L1403		@,
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	ldr	r3, [sp, #20]	@ id, %sfp
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	ldr	r2, [fp, #780]	@ _1352, g_44(D)->reminder
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	add	r3, r3, #1	@ _1353, id,
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	cmp	r2, r3	@ _1352, _1353
	beq	.L2097		@,
.L1404:
@ src/game/expedition.h:149:     if(pose==FIELD_FLUTTER)g->seasonal[g->season]|=bit;
	ldr	r3, [sp, #24]	@ action, %sfp
	cmp	r3, #3	@ action,
@ src/game/expedition.h:140:     unsigned id=region_species(g->region,slot), bit=1u<<g->region;
	mov	r3, #1	@ tmp2251,
	ldr	r2, [sp, #40]	@ _1339, %sfp
	lsl	r3, r3, r2	@ bit, tmp2251, _1339
@ src/game/expedition.h:149:     if(pose==FIELD_FLUTTER)g->seasonal[g->season]|=bit;
	ldreq	r2, [fp, #756]	@ _1359, g_44(D)->season
	addeq	r2, fp, r2, lsl #2	@ _2232, g, _1359,
@ src/game/expedition.h:149:     if(pose==FIELD_FLUTTER)g->seasonal[g->season]|=bit;
	ldreq	r1, [r2, #1416]	@ _1360, MEM <volatile uint32_t> [(volatile struct GameState *)_2232 + 1416B]
@ src/game/expedition.h:149:     if(pose==FIELD_FLUTTER)g->seasonal[g->season]|=bit;
	orreq	r1, r3, r1	@ _1361, bit, _1360
	streq	r1, [r2, #1416]	@ _1361, MEM <volatile uint32_t> [(volatile struct GameState *)_2232 + 1416B]
@ src/game/expedition.h:150:     g->photo_flags=0;
	mov	r2, #0	@ tmp2253,
	str	r2, [fp, #808]	@ tmp2253, g_44(D)->photo_flags
@ src/game/expedition.h:151:     if(g->trail_mode && g->trail_solved) {
	ldr	r2, [fp, #764]	@ _1362, g_44(D)->trail_mode
@ src/game/expedition.h:151:     if(g->trail_mode && g->trail_solved) {
	cmp	r2, #0	@ _1362,
	beq	.L1407		@,
@ src/game/expedition.h:151:     if(g->trail_mode && g->trail_solved) {
	ldr	r2, [fp, #768]	@ _1363, g_44(D)->trail_solved
@ src/game/expedition.h:151:     if(g->trail_mode && g->trail_solved) {
	cmp	r2, #0	@ _1363,
	beq	.L1407		@,
@ src/game/expedition.h:152:         g->score+=2;
	ldr	r2, [fp, #28]	@ _1364, g_44(D)->score
@ src/game/expedition.h:152:         g->score+=2;
	add	r2, r2, #2	@ _1365, _1364,
	str	r2, [fp, #28]	@ _1365, g_44(D)->score
@ src/game/expedition.h:153:         if(!(g->trip_marks&bit) && local_scene(g,pose,gold)) {
	ldr	r2, [fp, #776]	@ _1366, g_44(D)->trip_marks
@ src/game/expedition.h:153:         if(!(g->trip_marks&bit) && local_scene(g,pose,gold)) {
	tst	r3, r2	@ bit, _1366
	beq	.L2098		@,
.L1407:
@ src/game/expedition.h:157:     if(g->challenge_slot && !g->challenge_done) {
	ldr	r3, [fp, #828]	@ _1378, g_44(D)->challenge_slot
@ src/game/expedition.h:157:     if(g->challenge_slot && !g->challenge_done) {
	cmp	r3, #0	@ _1378,
	beq	.L1410		@,
@ src/game/expedition.h:157:     if(g->challenge_slot && !g->challenge_done) {
	ldr	r1, [fp, #832]	@ n, g_44(D)->challenge_done
@ src/game/expedition.h:157:     if(g->challenge_slot && !g->challenge_done) {
	cmp	r1, #0	@ n,
	bne	.L1410		@,
@ src/game/expedition.h:158:         g->trip_hits|=1u<<slot;
	ldr	r3, [fp, #844]	@ _1380, g_44(D)->trip_hits
@ src/game/expedition.h:158:         g->trip_hits|=1u<<slot;
	ldr	r2, [sp, #28]	@ bit, %sfp
	orr	r3, r2, r3	@ _1382, bit, _1380
	str	r3, [fp, #844]	@ _1382, g_44(D)->trip_hits
@ src/game/expedition.h:159:         unsigned goal=g->challenge_slot-1;
	ldr	r3, [fp, #828]	@ _1383, g_44(D)->challenge_slot
@ src/game/expedition.h:159:         unsigned goal=g->challenge_slot-1;
	sub	r3, r3, #1	@ goal, _1383,
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	cmp	r3, #2	@ goal,
	bhi	.L1412		@,
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	mov	ip, #7	@ tmp2259,
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	ldr	r2, [fp, #844]	@ _1385, g_44(D)->trip_hits
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	add	r0, r3, r3, lsl #1	@ _1386, goal, goal,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	ands	r2, r2, ip, lsl r0	@, bits, _1385, tmp2259,
	beq	.L1410		@,
.L1413:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r0, r2, #1	@ _1390, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r2, r2, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r1, r1, r0	@ n, n, _1390
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1413		@,
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	cmp	r1, #1	@ n,
	bls	.L1410		@,
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	ldr	r2, [fp, #8]	@ _1394, g_44(D)->habitat
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	cmp	r3, r2	@ goal, _1394
	beq	.L1414		@,
.L1410:
@ src/game/expedition.h:165:     g->trail_solved=0;
	mov	r3, #0	@ tmp2273,
	str	r3, [fp, #768]	@ tmp2273, g_44(D)->trail_solved
.L1403:
@ src/game/campaign.h:68:     const unsigned map = g->region, district = map / 3;
	ldr	r2, [fp, #124]	@ map, g_44(D)->region
@ src/game/campaign.h:68:     const unsigned map = g->region, district = map / 3;
	ldr	r3, .L2153+24	@ tmp2275,
	umull	r1, r3, r2, r3	@ tmp2599, tmp2274, map, tmp2274
	lsr	r3, r3, #1	@ district, tmp2274,
	str	r3, [sp, #32]	@ district, %sfp
@ src/game/species_data.h:64:     return visits[region][slot];
	str	r2, [sp, #24]	@ map, %sfp
	add	r3, r2, r2, lsl #3	@ tmp2279, map, map,
	ldr	r2, [sp, #16]	@ tmp2520, %sfp
	add	r3, r2, r3	@ tmp2280, tmp2520, tmp2279
	ldr	r2, [sp, #20]	@ id, %sfp
	add	r3, r3, r2	@ tmp2281, tmp2280, id
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _1222, visits[map_1219][id_1144]
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
@ src/game/species_data.h:64:     return visits[region][slot];
	str	r3, [sp, #36]	@ _1222, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	bl	rules_focus_start		@
	str	r0, [sp, #40]	@ tmp2579, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
	bl	rules_focus_width		@
@ src/game/campaign.h:71:     int clean = !g->focus_misses;
	ldr	ip, [fp, #72]	@ _1224, g_44(D)->focus_misses
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	cmp	ip, #0	@ _1224,
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	movne	r3, #0	@ iftmp.170_1249,
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	ldr	r2, [sp, #24]	@ map, %sfp
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	strne	r3, [sp, #24]	@ iftmp.170_1249, %sfp
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	bne	.L1415		@,
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	ldr	r3, [sp, #40]	@ _1435, %sfp
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	ldr	r1, [fp, #64]	@ _1225, g_44(D)->focus_pos
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	sub	r0, r0, #2	@ _1437, _1436,
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	add	r3, r3, r0, lsr #1	@ _1439, _1435, _1437,
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	cmp	r1, r3	@ _1225, _1439
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	strcc	ip, [sp, #24]	@ _1224, %sfp
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	bcc	.L1415		@,
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	ldr	r1, [fp, #64]	@ _1226, g_44(D)->focus_pos
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	add	r3, r3, #2	@ _1227, _1439,
@ src/game/campaign.h:72:     int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
	cmp	r1, r3	@ _1226, _1227
	movcs	r3, #0	@ iftmp.170_1249,
	movcc	r3, #1	@ iftmp.170_1249,
	str	r3, [sp, #24]	@ iftmp.170_1249, %sfp
.L1415:
	add	r1, fp, r2, lsl #2	@ _566, g, map,
@ src/game/campaign.h:74:     g->region_seen[map] |= 1u << slot;
	ldr	r0, [r1, #152]	@ _1229, MEM <volatile uint32_t> [(volatile struct GameState *)_566 + 152B]
@ src/game/campaign.h:74:     g->region_seen[map] |= 1u << slot;
	ldr	r3, [sp, #28]	@ bit, %sfp
	orr	r0, r3, r0	@ _1231, bit, _1229
@ src/game/campaign.h:73:     unsigned map_bit = 1u << map;
	mov	r3, #1	@ tmp3137,
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	ldr	lr, [sp, #36]	@ _1222, %sfp
@ src/game/campaign.h:73:     unsigned map_bit = 1u << map;
	lsl	r3, r3, r2	@ map_bit, tmp3137, map
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	cmp	lr, #31	@ _1222,
@ src/game/campaign.h:73:     unsigned map_bit = 1u << map;
	str	r3, [sp, #40]	@ map_bit, %sfp
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	ldrhi	r3, [sp, #36]	@ _1222, %sfp
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	movls	r3, #1	@ tmp3136,
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	subhi	lr, r3, #32	@ _1236, _1222,
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	movhi	r3, #1	@ tmp3135,
@ src/game/campaign.h:74:     g->region_seen[map] |= 1u << slot;
	str	r0, [r1, #152]	@ _1231, MEM <volatile uint32_t> [(volatile struct GameState *)_566 + 152B]
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	ldrls	r0, [fp, #144]	@ _1232, g_44(D)->atlas_seen
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	ldrhi	r0, [fp, #680]	@ _1235, g_44(D)->atlas_high
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	orrls	r0, r0, r3, lsl lr	@ _1234, _1232, tmp3136,
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	orrhi	r0, r0, r3, lsl lr	@ _1238, _1235, tmp3135,
@ src/game/campaign.h:75:     if(species<32) g->atlas_seen |= 1u << species;
	strls	r0, [fp, #144]	@ _1234, g_44(D)->atlas_seen
@ src/game/campaign.h:76:     else g->atlas_high |= 1u << (species-32);
	strhi	r0, [fp, #680]	@ _1238, g_44(D)->atlas_high
@ src/game/campaign.h:77:     if (clean) g->clean_count++;
	cmp	ip, #0	@ _1224,
@ src/game/campaign.h:77:     if (clean) g->clean_count++;
	ldreq	r3, [fp, #256]	@ _1239, g_44(D)->clean_count
@ src/game/campaign.h:77:     if (clean) g->clean_count++;
	addeq	r3, r3, #1	@ _1240, _1239,
	streq	r3, [fp, #256]	@ _1240, g_44(D)->clean_count
@ src/game/campaign.h:78:     if (g->airborne) g->flight_count++;
	ldr	r3, [fp, #92]	@ _1241, g_44(D)->airborne
@ src/game/campaign.h:78:     if (g->airborne) g->flight_count++;
	cmp	r3, #0	@ _1241,
@ src/game/campaign.h:78:     if (g->airborne) g->flight_count++;
	ldrne	r3, [fp, #260]	@ _1242, g_44(D)->flight_count
@ src/game/campaign.h:78:     if (g->airborne) g->flight_count++;
	addne	r3, r3, #1	@ _1243, _1242,
	strne	r3, [fp, #260]	@ _1243, g_44(D)->flight_count
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldr	r3, .L2153+24	@ tmp2297,
	umull	r0, r3, r2, r3	@ tmp2600, tmp2296, map, tmp2296
	bic	lr, r3, #1	@ tmp2299, tmp2296,
	add	lr, lr, r3, lsr #1	@ tmp2300, tmp2299, tmp2296,
@ src/game/campaign.h:80:     switch (district) {
	ldr	r0, .L2153+12	@ tmp2301,
	ldr	r3, [sp, #32]	@ district, %sfp
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	sub	lr, r2, lr	@ _1763, map, tmp2300
@ src/game/campaign.h:80:     switch (district) {
	cmp	r3, #3	@ district,
	bhi	.L1420		@
	add	r0, r0, r3	@ tmp2601, tmp2301, district
	ldrh	r0, [r0, r3]	@ tmp2601, district
	add	pc, pc, r0, lsl #2	@ tmp2601
.Lrtx1422:
	nop	
	.section	.rodata
	.align	1
.L1422:
	.2byte	(.L1425-.Lrtx1422-4)/4
	.2byte	(.L1424-.Lrtx1422-4)/4
	.2byte	(.L1423-.Lrtx1422-4)/4
	.2byte	(.L1421-.Lrtx1422-4)/4
	.text
	.p2align 2
.L1421:
@ src/game/campaign.h:99:         if (clean && g->airborne) g->flight_guard = 1;
	cmp	ip, #0	@ _1224,
	bne	.L1420		@,
@ src/game/campaign.h:99:         if (clean && g->airborne) g->flight_guard = 1;
	ldr	r3, [fp, #92]	@ _1260, g_44(D)->airborne
@ src/game/campaign.h:99:         if (clean && g->airborne) g->flight_guard = 1;
	cmp	r3, #0	@ _1260,
@ src/game/campaign.h:99:         if (clean && g->airborne) g->flight_guard = 1;
	movne	r3, #1	@ tmp2313,
	strne	r3, [fp, #252]	@ tmp2313, g_44(D)->flight_guard
.L1420:
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	lr, #2	@ _1763,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	movne	r3, #9	@ iftmp.51_1264,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldreq	r3, [sp, #16]	@ tmp2520, %sfp
	ldreq	r0, [sp, #32]	@ district, %sfp
	addeq	r3, r3, r0	@ tmp2315, tmp2520, district
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	ldrbeq	r3, [r3, #1608]	@ zero_extendqisi2	@ iftmp.51_1264, subjects[district_1220]
@ src/game/campaign.h:103:     if (slot == boss && centered && (map != 11 || g->airborne)) {
	add	r0, sp, #20	@,,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	str	r3, [sp, #16]	@ iftmp.51_1264, %sfp
@ src/game/campaign.h:103:     if (slot == boss && centered && (map != 11 || g->airborne)) {
	ldr	ip, [sp, #16]	@ iftmp.51_1264, %sfp
	ldm	r0, {r0, r3}	@,,
	cmp	r0, ip	@ id, iftmp.51_1264
	movne	r3, #0	@, tmp2323
	andeq	r3, r3, #1	@,, tmp2323, tmp2323
	cmp	r3, #0	@ tmp2323,
	beq	.L1429		@,
@ src/game/campaign.h:103:     if (slot == boss && centered && (map != 11 || g->airborne)) {
	cmp	r2, #11	@ map,
	beq	.L2099		@,
.L1434:
@ src/game/campaign.h:105:         g->badges |= 1u << (8 + district);
	ldr	r3, [sp, #32]	@ district, %sfp
@ src/game/campaign.h:104:         g->boss_mask |= map_bit;
	ldr	ip, [sp, #40]	@ map_bit, %sfp
@ src/game/campaign.h:105:         g->badges |= 1u << (8 + district);
	add	r0, r3, #8	@ _1272, district,
@ src/game/campaign.h:104:         g->boss_mask |= map_bit;
	ldr	r3, [fp, #232]	@ _1269, g_44(D)->boss_mask
@ src/game/campaign.h:104:         g->boss_mask |= map_bit;
	orr	r3, ip, r3	@ _1270, map_bit, _1269
@ src/game/campaign.h:105:         g->badges |= 1u << (8 + district);
	mov	ip, #1	@ tmp3134,
@ src/game/campaign.h:104:         g->boss_mask |= map_bit;
	str	r3, [fp, #232]	@ _1270, g_44(D)->boss_mask
@ src/game/campaign.h:105:         g->badges |= 1u << (8 + district);
	ldr	r3, [fp, #228]	@ _1271, g_44(D)->badges
@ src/game/campaign.h:105:         g->badges |= 1u << (8 + district);
	orr	r3, r3, ip, lsl r0	@ _1274, _1271, tmp3134,
	str	r3, [fp, #228]	@ _1274, g_44(D)->badges
.L1429:
@ src/game/campaign.h:107:     if (rules_count(g->region_seen[map]) >= campaign_goal(map) &&
	ldr	r3, [r1, #152]	@ bits, MEM <volatile uint32_t> [(volatile struct GameState *)_566 + 152B]
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	cmp	r3, #0	@ bits,
@ src/game/rules.c:6:     uint32_t n=0;
	movne	r0, #0	@ n,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	beq	.L1439		@,
.L1436:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	ip, r3, #1	@ _1277, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r3, r3, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r0, r0, ip	@ n, n, _1277
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1436		@,
@ src/game/campaign_rules_data.h:61: unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
	ldr	r3, .L2153+24	@ tmp2331,
	umull	ip, r3, r2, r3	@ tmp2602, tmp2330, map, tmp2330
@ src/game/campaign_rules_data.h:61: unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
	add	r3, lr, r3, lsr #2	@ _14, _1763, tmp2330,
	add	r3, r3, #3	@ _1283, _14,
@ src/game/campaign.h:107:     if (rules_count(g->region_seen[map]) >= campaign_goal(map) &&
	cmp	r0, r3	@ n, _1283
	bcc	.L1439		@,
@ src/game/campaign.h:107:     if (rules_count(g->region_seen[map]) >= campaign_goal(map) &&
	ldr	r3, [sp, #16]	@ iftmp.51_1264, %sfp
	cmp	r3, #9	@ iftmp.51_1264,
	beq	.L1440		@,
@ src/game/campaign.h:108:         (boss == 9 || (g->boss_mask & map_bit))) {
	ldr	r3, [fp, #232]	@ _1284, g_44(D)->boss_mask
@ src/game/campaign.h:108:         (boss == 9 || (g->boss_mask & map_bit))) {
	ldr	r0, [sp, #40]	@ map_bit, %sfp
	tst	r0, r3	@ map_bit, _1284
	beq	.L1439		@,
.L1440:
@ src/game/campaign.h:109:         int was_cleared = (g->cleared_mask & map_bit) != 0;
	ldr	r3, [fp, #204]	@ _1286, g_44(D)->cleared_mask
@ src/game/campaign.h:113:         if (map == REGION_COUNT-1 && !was_cleared) {
	ldr	r0, [sp, #40]	@ map_bit, %sfp
	and	r3, r3, r0	@ tmp2337, _1286, map_bit
@ src/game/campaign.h:113:         if (map == REGION_COUNT-1 && !was_cleared) {
	cmp	r2, #11	@ map,
	cmpeq	r3, #0	@, tmp2337,
@ src/game/campaign.h:110:         g->cleared_mask |= map_bit;
	ldr	r3, [fp, #204]	@ _1288, g_44(D)->cleared_mask
@ src/game/campaign.h:110:         g->cleared_mask |= map_bit;
	orr	r3, r0, r3	@ _1289, map_bit, _1288
	str	r3, [fp, #204]	@ _1289, g_44(D)->cleared_mask
@ src/game/campaign.h:113:         if (map == REGION_COUNT-1 && !was_cleared) {
@ src/game/campaign.h:114:             g->finale_ticks = FINALE_TICKS;
	moveq	r3, #260	@ tmp2343,
	streq	r3, [fp, #640]	@ tmp2343, g_44(D)->finale_ticks
@ src/game/campaign.h:115:             g->finale_played = 1;
	moveq	r3, #1	@ tmp2344,
	streq	r3, [fp, #648]	@ tmp2344, g_44(D)->finale_played
.L1441:
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	ldr	r3, [fp, #128]	@ _1429, g_44(D)->unlocked
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	add	r3, r3, #1	@ _1525, _1429,
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	cmp	r3, #11	@ _1525,
	bhi	.L1439		@,
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	mov	r2, #1	@ tmp2348,
	b	.L1442		@
.L1443:
@ src/game/campaign.h:120:             g->unlocked++;
	ldr	r3, [fp, #128]	@ _1293, g_44(D)->unlocked
@ src/game/campaign.h:120:             g->unlocked++;
	add	r3, r3, #1	@ _1294, _1293,
	str	r3, [fp, #128]	@ _1294, g_44(D)->unlocked
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	ldr	r3, [fp, #128]	@ _1295, g_44(D)->unlocked
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	add	r3, r3, #1	@ _1296, _1295,
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	cmp	r3, #11	@ _1296,
	bhi	.L1439		@,
.L1442:
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	ldr	r3, [fp, #204]	@ _1297, g_44(D)->cleared_mask
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	ldr	r0, [fp, #128]	@ _1298, g_44(D)->unlocked
@ src/game/campaign.h:119:         while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
	ands	r3, r3, r2, lsl r0	@, tmp2603, _1297, tmp2348,
	bne	.L1443		@,
.L1439:
@ src/game/campaign.h:123:     atlas_badges(g);
	mov	r0, fp	@, g
	str	r1, [sp, #16]	@ _566, %sfp
	bl	atlas_badges		@
@ src/game/campaign.h:125:     if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
	ldr	r3, [fp, #144]	@ _1301, g_44(D)->atlas_seen
@ src/game/campaign.h:125:     if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
	and	r3, r3, #360710144	@ _1302, _1301,
@ src/game/campaign.h:125:     if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
	cmp	r3, #360710144	@ _1302,
	ldr	r1, [sp, #16]	@ _566, %sfp
@ src/game/campaign.h:125:     if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
	ldreq	r3, [fp, #228]	@ _1303, g_44(D)->badges
@ src/game/campaign.h:125:     if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
	orreq	r3, r3, #16	@ _1304, _1303,
	streq	r3, [fp, #228]	@ _1304, g_44(D)->badges
.L1438:
@ src/game/campaign.h:126:     if (g->clean_count >= 10) g->badges |= 1u << 5;
	ldr	r3, [fp, #256]	@ _1305, g_44(D)->clean_count
@ src/game/campaign.h:126:     if (g->clean_count >= 10) g->badges |= 1u << 5;
	cmp	r3, #9	@ _1305,
@ src/game/campaign.h:126:     if (g->clean_count >= 10) g->badges |= 1u << 5;
	ldrhi	r3, [fp, #228]	@ _1306, g_44(D)->badges
@ src/game/campaign.h:126:     if (g->clean_count >= 10) g->badges |= 1u << 5;
	orrhi	r3, r3, #32	@ _1307, _1306,
	strhi	r3, [fp, #228]	@ _1307, g_44(D)->badges
@ src/game/campaign.h:127:     if (g->flight_count >= 5) g->badges |= 1u << 6;
	ldr	r3, [fp, #260]	@ _1308, g_44(D)->flight_count
@ src/game/campaign.h:127:     if (g->flight_count >= 5) g->badges |= 1u << 6;
	cmp	r3, #4	@ _1308,
@ src/game/campaign.h:127:     if (g->flight_count >= 5) g->badges |= 1u << 6;
	ldrhi	r3, [fp, #228]	@ _1309, g_44(D)->badges
@ src/game/campaign.h:127:     if (g->flight_count >= 5) g->badges |= 1u << 6;
	orrhi	r3, r3, #64	@ _1310, _1309,
	strhi	r3, [fp, #228]	@ _1310, g_44(D)->badges
@ src/game/campaign.h:128:     if (g->region_seen[map] == 511) g->badges |= 1u << 7;
	ldr	r3, .L2153+20	@ tmp2350,
@ src/game/campaign.h:128:     if (g->region_seen[map] == 511) g->badges |= 1u << 7;
	ldr	r2, [r1, #152]	@ _1311, MEM <volatile uint32_t> [(volatile struct GameState *)_566 + 152B]
@ src/game/campaign.h:128:     if (g->region_seen[map] == 511) g->badges |= 1u << 7;
	cmp	r2, r3	@ _1311, tmp2350
@ src/game/campaign.h:128:     if (g->region_seen[map] == 511) g->badges |= 1u << 7;
	ldreq	r3, [fp, #228]	@ _1312, g_44(D)->badges
@ src/game/campaign.h:128:     if (g->region_seen[map] == 511) g->badges |= 1u << 7;
	orreq	r3, r3, #128	@ _1313, _1312,
	streq	r3, [fp, #228]	@ _1313, g_44(D)->badges
@ src/game/campaign.h:129:     if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
	ldr	r3, .L2153+16	@ tmp2352,
@ src/game/campaign.h:129:     if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
	ldr	r2, [fp, #204]	@ _1314, g_44(D)->cleared_mask
@ src/game/campaign.h:129:     if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
	bics	r3, r3, r2	@ tmp2604, tmp2352, _1314
@ src/game/campaign.h:129:     if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
	ldreq	r3, [fp, #228]	@ _1316, g_44(D)->badges
@ src/game/campaign.h:129:     if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
	orreq	r3, r3, #4096	@ _1317, _1316,
	streq	r3, [fp, #228]	@ _1317, g_44(D)->badges
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	ldr	r3, [sp, #24]	@ iftmp.170_1249, %sfp
	cmp	r3, #0	@ iftmp.170_1249,
	bne	.L2100		@,
.L1449:
@ src/game/campaign.h:133:     if (g->cleared_mask & (1u << SEA_MAP)) g->badges |= 1u << 16;
	ldr	r3, [fp, #204]	@ _1329, g_44(D)->cleared_mask
@ src/game/campaign.h:133:     if (g->cleared_mask & (1u << SEA_MAP)) g->badges |= 1u << 16;
	tst	r3, #4096	@ _1329,
@ src/game/campaign.h:133:     if (g->cleared_mask & (1u << SEA_MAP)) g->badges |= 1u << 16;
	ldrne	r3, [fp, #228]	@ _1331, g_44(D)->badges
@ src/game/campaign.h:133:     if (g->cleared_mask & (1u << SEA_MAP)) g->badges |= 1u << 16;
	orrne	r3, r3, #65536	@ _1332, _1331,
	strne	r3, [fp, #228]	@ _1332, g_44(D)->badges
@ src/game/campaign.h:134:     if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
	ldr	r3, .L2153+20	@ tmp2359,
@ src/game/campaign.h:134:     if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
	ldr	r2, [fp, #200]	@ _1333, g_44(D)->region_seen[12]
@ src/game/campaign.h:134:     if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
	cmp	r2, r3	@ _1333, tmp2359
@ src/game/campaign.h:134:     if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
	ldreq	r3, [fp, #228]	@ _1334, g_44(D)->badges
@ src/game/campaign.h:134:     if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
	orreq	r3, r3, #131072	@ _1335, _1334,
	streq	r3, [fp, #228]	@ _1335, g_44(D)->badges
@ src/game/rules.c:364:     g->energy_earned=g->energy-energy_before;
	ldr	r2, [sp, #52]	@ energy_before, %sfp
@ src/game/rules.c:364:     g->energy_earned=g->energy-energy_before;
	ldr	r3, [fp, #16]	@ _1175, g_44(D)->energy
@ src/game/rules.c:364:     g->energy_earned=g->energy-energy_before;
	sub	r3, r3, r2	@ _1176, _1175, energy_before
@ src/game/rules.c:364:     g->energy_earned=g->energy-energy_before;
	str	r3, [fp, #692]	@ _1176, g_44(D)->energy_earned
@ src/game/rules.c:365:     g->earned_badges=g->badges & ~previous_badges;
	ldr	r3, [fp, #228]	@ _1177, g_44(D)->badges
@ src/game/rules.c:365:     g->earned_badges=g->badges & ~previous_badges;
	ldr	r2, [sp, #48]	@ previous_badges, %sfp
	bic	r3, r3, r2	@ _1179, _1177, previous_badges
@ src/game/rules.c:365:     g->earned_badges=g->badges & ~previous_badges;
	str	r3, [fp, #264]	@ _1179, g_44(D)->earned_badges
@ src/game/rules.c:366:     badge_banner_set(g,g->earned_badges);
	ldr	r2, [fp, #264]	@ _1180, g_44(D)->earned_badges
@ src/game/rules.c:170:     if (!earned) return;
	cmp	r2, #0	@ _1180,
	beq	.L1454		@,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	tst	r2, #131072	@ _1180,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	mov	r3, #17	@ i,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	bne	.L1456		@,
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	mov	r1, #1	@ tmp2534,
	b	.L1459		@
.L1457:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	ands	r0, r2, r1, lsl r3	@, tmp2605, _1180, tmp2534,
	bne	.L1456		@,
.L1459:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	subs	r3, r3, #1	@ i, i,
	bcs	.L1457		@,
.L1458:
@ src/game/rules.c:172:     g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
	mov	r3, #180	@ tmp2365,
	str	r3, [fp, #268]	@ tmp2365, g_44(D)->badge_banner_ticks
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _1446, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _1447, _1446,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _1448, _1447,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, #11	@ _1449, _1448,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _1449, g_44(D)->sound_event
	ldr	r2, [sp, #12]	@ i, %sfp
.L1462:
	add	r3, fp, r2, lsl #2	@ _1106, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _1451, MEM <volatile uint32_t> [(volatile struct GameState *)_1106 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _1451,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2101		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1462		@,
.L1461:
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	ldr	r3, [fp, #632]	@ _1444, g_44(D)->badge_ping
@ src/game/rules.c:174:     g->badge_ping++;                                        /* diagnostic counter only */
	add	r3, r3, #1	@ _1445, _1444,
	str	r3, [fp, #632]	@ _1445, g_44(D)->badge_ping
.L1454:
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	mov	r2, #1	@ tmp2369,
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	ldr	r3, [fp, #8]	@ _1181, g_44(D)->habitat
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	str	r3, [fp, #52]	@ _1181, g_44(D)->location
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	ldr	r3, [fp, #32]	@ _1182, g_44(D)->seen
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	ldr	r1, [sp, #28]	@ bit, %sfp
	orr	r3, r1, r3	@ _1183, bit, _1182
	str	r3, [fp, #32]	@ _1183, g_44(D)->seen
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	ldr	r3, [fp, #36]	@ _1184, g_44(D)->observations
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	add	r3, r3, r2	@ _1185, _1184,
	str	r3, [fp, #36]	@ _1185, g_44(D)->observations
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
@ src/game/rules.c:367:     g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
	str	r2, [fp, #40]	@ tmp2369, g_44(D)->message
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	bl	rules_focus_start		@
	str	r0, [sp, #12]	@ _1454, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	mov	r0, fp	@, g
	bl	rules_focus_width		@
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	ldr	r1, [sp, #12]	@ _1454, %sfp
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	sub	r3, r0, #2	@ _1456, tmp2583,
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	add	r3, r1, r3, lsr #1	@ _1458, _1454, _1456,
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	mov	r0, fp	@, g
@ src/game/rules.c:58:     return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
	str	r3, [sp, #12]	@ _1458, %sfp
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	bl	rules_subject		@
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	ldr	r3, [sp, #20]	@ id, %sfp
	cmp	r3, r0	@ id, tmp2584
	mov	r2, #1	@ tmp2369,
	ldr	r3, [sp, #12]	@ _1458, %sfp
	beq	.L2102		@,
.L1464:
@ src/game/rules.c:375:     if((g->seen&mask)==mask) g->score+=4;
	ldr	r2, [fp, #32]	@ _1201, g_44(D)->seen
@ src/game/rules.c:375:     if((g->seen&mask)==mask) g->score+=4;
	ldr	r1, [sp, #44]	@ mask, %sfp
	bics	r2, r1, r2	@ tmp2606, mask, _1201
@ src/game/rules.c:375:     if((g->seen&mask)==mask) g->score+=4;
	ldreq	r2, [fp, #28]	@ _1203, g_44(D)->score
@ src/game/rules.c:375:     if((g->seen&mask)==mask) g->score+=4;
	addeq	r2, r2, #4	@ _1204, _1203,
	streq	r2, [fp, #28]	@ _1204, g_44(D)->score
@ src/game/rules.c:376:     if(g->seen==511) g->score+=8;
	ldr	r2, .L2153+20	@ tmp2379,
@ src/game/rules.c:376:     if(g->seen==511) g->score+=8;
	ldr	r1, [fp, #32]	@ _1205, g_44(D)->seen
@ src/game/rules.c:376:     if(g->seen==511) g->score+=8;
	cmp	r1, r2	@ _1205, tmp2379
@ src/game/rules.c:376:     if(g->seen==511) g->score+=8;
	ldreq	r2, [fp, #28]	@ _1206, g_44(D)->score
@ src/game/rules.c:376:     if(g->seen==511) g->score+=8;
	addeq	r2, r2, #8	@ _1207, _1206,
	streq	r2, [fp, #28]	@ _1207, g_44(D)->score
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	ldr	r2, [fp, #264]	@ i, g_44(D)->earned_badges
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	cmp	r2, #0	@ i,
	bne	.L1470		@,
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	ldr	r1, [fp, #72]	@ _1209, g_44(D)->focus_misses
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	cmp	r1, #0	@ _1209,
	bne	.L1570		@,
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	ldr	r1, [fp, #64]	@ _1210, g_44(D)->focus_pos
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	cmp	r1, r3	@ _1210, _1458
	bcc	.L1570		@,
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	ldr	r1, [fp, #64]	@ _1211, g_44(D)->focus_pos
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	add	r3, r3, #2	@ _1212, _1458,
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	cmp	r1, r3	@ _1211, _1212
	movcc	r1, #10	@ iftmp.154_1213,
	movcs	r1, #9	@ iftmp.154_1213,
.L1471:
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _1459, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _1460, _1459,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _1461, _1460,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, r1	@ _1462, _1461, iftmp.154_1213
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _1462, g_44(D)->sound_event
.L1473:
	add	r3, fp, r2, lsl #2	@ _1513, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _1464, MEM <volatile uint32_t> [(volatile struct GameState *)_1513 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _1464,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2103		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1473		@,
.L1470:
@ src/game/rules.c:378:     if(g->airborne) {
	ldr	r3, [fp, #92]	@ _1214, g_44(D)->airborne
@ src/game/rules.c:378:     if(g->airborne) {
	cmp	r3, #0	@ _1214,
	beq	.L1475		@,
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	mov	r2, #0	@ tmp2384,
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	ldr	r3, [fp, #100]	@ _1215, g_44(D)->bird_x
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	sub	r3, r3, #120	@ _1216, _1215,
	str	r3, [fp, #100]	@ _1216, g_44(D)->bird_x
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	ldr	r3, [fp, #104]	@ _1217, g_44(D)->bird_y
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	sub	r3, r3, #56	@ _1218, _1217,
	str	r3, [fp, #104]	@ _1218, g_44(D)->bird_y
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	str	r2, [fp, #112]	@ tmp2384, g_44(D)->camera_y
@ src/game/rules.c:380:         g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
	str	r2, [fp, #108]	@ tmp2384, g_44(D)->camera_x
.L1475:
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	mov	r3, #0	@ tmp2387,
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	mov	r2, #5	@ tmp2386,
	str	r2, [fp, #4]	@ tmp2386, g_44(D)->phase
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	str	r3, [fp, #92]	@ tmp2387, g_44(D)->airborne
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	str	r3, [fp, #60]	@ tmp2387, g_44(D)->focus_ticks
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	str	r3, [fp, #76]	@ tmp2387, g_44(D)->focus_stage
@ src/game/rules.c:382:     g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
	str	r3, [fp, #80]	@ tmp2387, g_44(D)->follow_left
	b	.L1382		@
.L1423:
@ src/game/campaign.h:91:         if (birds[species].preferred == g->time) {
	mov	r3, #24	@ tmp2306,
	ldr	r0, [sp, #16]	@ tmp2307, %sfp
	ldr	ip, [sp, #36]	@ _1222, %sfp
	mla	r0, r3, ip, r0	@ tmp2307, tmp2306, _1222, tmp2307
@ src/game/campaign.h:91:         if (birds[species].preferred == g->time) {
	ldr	r3, [fp, #24]	@ _1254, g_44(D)->time
@ src/game/campaign.h:91:         if (birds[species].preferred == g->time) {
	ldr	r0, [r0, #420]	@ birds[_1222].preferred, birds[_1222].preferred
	cmp	r0, r3	@ birds[_1222].preferred, _1254
	beq	.L2104		@,
.L1430:
@ src/game/campaign.h:96:         } else g->time_chain = 0;
	mov	r3, #0	@ tmp2312,
	str	r3, [fp, #248]	@ tmp2312,
	b	.L1420		@
.L1424:
@ src/game/campaign.h:88:         if (centered) gain_energy(g, 1);
	ldr	r3, [sp, #24]	@ iftmp.170_1249, %sfp
	cmp	r3, #0	@ iftmp.170_1249,
	bne	.L1428		@,
@ src/game/campaign_rules_data.h:64:     return map % 3 == 2 ? subjects[map / 3] : 9;
	cmp	lr, #2	@ _1763,
	moveq	r3, #2	@ iftmp.51_1264,
	movne	r3, #9	@ iftmp.51_1264,
	str	r3, [sp, #16]	@ iftmp.51_1264, %sfp
	b	.L1429		@
.L1425:
@ src/game/campaign.h:82:         if (g->tide_pass && g->habitat != g->location) {
	ldr	r3, [fp, #244]	@ _1244, g_44(D)->tide_pass
@ src/game/campaign.h:82:         if (g->tide_pass && g->habitat != g->location) {
	cmp	r3, #0	@ _1244,
	beq	.L1420		@,
@ src/game/campaign.h:82:         if (g->tide_pass && g->habitat != g->location) {
	ldr	r0, [fp, #8]	@ _1245, g_44(D)->habitat
@ src/game/campaign.h:82:         if (g->tide_pass && g->habitat != g->location) {
	ldr	r3, [fp, #52]	@ _1246, g_44(D)->location
@ src/game/campaign.h:82:         if (g->tide_pass && g->habitat != g->location) {
	cmp	r0, r3	@ _1245, _1246
	beq	.L1420		@,
@ src/game/campaign.h:83:             g->tide_pass = 0;
	mov	r3, #0	@ tmp2302,
	str	r3, [fp, #244]	@ tmp2302, g_44(D)->tide_pass
@ src/game/campaign.h:84:             g->badges |= 1u << 15;
	ldr	r3, [fp, #228]	@ _1247, g_44(D)->badges
@ src/game/campaign.h:84:             g->badges |= 1u << 15;
	orr	r3, r3, #32768	@ _1248, _1247,
	str	r3, [fp, #228]	@ _1248, g_44(D)->badges
	b	.L1420		@
.L1134:
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	ldr	r3, [fp, #744]	@ _209, g_44(D)->first_photo
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	cmp	r3, #0	@ _209,
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	ldrne	r3, [fp, #744]	@ _210, g_44(D)->first_photo
@ src/game/campaign.h:497:         g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
	subne	r3, r3, #1	@ _209, _210,
	b	.L1135		@
.L1219:
@ src/game/campaign.h:170:     if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
	cmp	r3, #5	@ step,
	beq	.L2105		@,
@ src/game/campaign.h:171:     if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
	cmp	r3, #12	@ step,
	bne	.L1224		@,
@ src/game/campaign.h:171:     if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
	tst	r4, #16	@ keys,
	bne	.L2106		@,
.L1225:
@ src/game/campaign.h:189:     g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
	tst	r4, #64	@ keys,
	beq	.L1216		@,
.L2034:
@ src/game/campaign.h:189:     g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
	mov	r3, #1	@ tmp1876,
.L2036:
	str	r3, [fp, #236]	@ tmp1876,
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	ldr	r3, [fp, #4]	@ _605,
@ src/game/campaign.h:515:     if (g->phase==TITLE) return title_input(g, keys);
	cmp	r3, #0	@ _605,
	bne	.L1218		@,
	b	.L1217		@
.L2073:
@ src/game/guide_rules.h:87:         if(!(keys&(KEY_A|KEY_B|KEY_R)))return 0;
	add	r3, r3, #248	@ _286, _286,
	and	r3, r3, r4	@ _286, _286, keys
@ src/game/guide_rules.h:87:         if(!(keys&(KEY_A|KEY_B|KEY_R)))return 0;
	cmp	r3, #0	@ _286,
	beq	.L1370		@,
@ src/game/guide_rules.h:88:         g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
	mov	r3, #0	@ tmp1511,
@ src/game/guide_rules.h:88:         g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
	mov	r2, #7	@ tmp1510,
	str	r2, [fp, #4]	@ tmp1510, g_44(D)->phase
@ src/game/guide_rules.h:88:         g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
	str	r3, [fp, #400]	@ tmp1511, g_44(D)->save_result
@ src/game/guide_rules.h:88:         g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
	str	r3, [fp, #388]	@ tmp1511, g_44(D)->menu_row
@ src/game/guide_rules.h:88:         g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
	str	r3, [fp, #392]	@ tmp1511, g_44(D)->menu_screen
@ src/game/guide_rules.h:89:         return 1;
	b	.L1382		@
.L1483:
@ src/game/rules.c:458:     else if(keys&KEY_B) {
	tst	r4, #2	@ keys,
	beq	.L1485		@,
@ src/game/rules.c:459:         if(g->day==3) {g->phase=RESULTS;g->message=MSG_DONE;}
	ldr	r3, [fp, #20]	@ _131, g_44(D)->day
@ src/game/rules.c:459:         if(g->day==3) {g->phase=RESULTS;g->message=MSG_DONE;}
	cmp	r3, #3	@ _131,
	bne	.L1486		@,
@ src/game/rules.c:459:         if(g->day==3) {g->phase=RESULTS;g->message=MSG_DONE;}
	mov	r3, #2	@ tmp2399,
	str	r3, [fp, #4]	@ tmp2399, g_44(D)->phase
@ src/game/rules.c:459:         if(g->day==3) {g->phase=RESULTS;g->message=MSG_DONE;}
	mov	r3, #6	@ tmp2400,
	str	r3, [fp, #40]	@ tmp2400, g_44(D)->message
	b	.L1382		@
.L1389:
@ src/game/rules.c:425:             if(keys&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT)) move_camera(g,keys);
	mov	r1, r4	@, keys
	mov	r0, fp	@, g
	str	r3, [sp, #12]	@ iftmp.157_1350, %sfp
	bl	move_camera		@
@ src/game/rules.c:426:             if(keys&KEY_A) {
	ldr	r3, [sp, #12]	@ iftmp.157_1350, %sfp
	cmp	r3, #0	@ iftmp.157_1350,
	bne	.L1392		@,
@ src/game/rules.c:506:     if(!handle_input(g,keys)) return 0;
	tst	r4, #241	@ keys,
	bne	.L1382		@,
	b	.L1370		@
.L2084:
	ldr	r0, [sp, #12]	@ scale, %sfp
.L1161:
	sub	r2, r1, r7	@ ivtmp.776, px, _549
@ src/game/sea_geometry.h:46: static inline int sea_in_circle(int dx,int dy,int r) { return dx*dx+dy*dy<=r*r; }
	mov	r1, r5	@ _612, iftmp.42_611
	mov	r10, #0	@ y,
	mul	r1, r5, r1	@ _612, iftmp.42_611, _612
	mov	r5, r1	@ _612, _612
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	add	r1, r8, r6	@ tmp1725, tmp2523, i
	add	r1, fp, r1, lsl #3	@ tmp1727, g, tmp1725,
	str	r1, [sp, #12]	@ tmp1727, %sfp
	str	r9, [sp, #24]	@ _1535, %sfp
	str	r8, [sp, #32]	@ tmp2523, %sfp
	mov	r9, r10	@ y, y
	mov	r1, ip	@ ivtmp.782, ivtmp.782
	mov	r8, r0	@ scale, scale
	str	r6, [sp, #28]	@ i, %sfp
.L1170:
	mov	r10, r8	@ scale, scale
	mov	r6, r2	@ ivtmp.776, ivtmp.776
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	mov	r7, #0	@ x,
	mov	r8, r1	@ ivtmp.782, ivtmp.782
	str	r2, [sp, #40]	@ ivtmp.776, %sfp
.L1169:
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	ldr	r3, [sp, #12]	@ tmp1727, %sfp
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	ldr	r2, .L2153+24	@ tmp1730,
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	ldr	r0, [r3, #496]	@ _591, MEM[(const volatile struct GameState *)g_44(D)].flock[i_2263].species
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	ldr	r1, [fp, #440]	@ _592, MEM[(const volatile struct GameState *)g_44(D)].sea_clock
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	umull	r3, r2, r1, r2	@ tmp2590, tmp1730, _592, tmp1730
	lsr	r1, r2, #2	@ _593, tmp1730,
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	mov	r3, r9	@, y
	mov	r2, r7	@, x
	and	r1, r1, #1	@, _593,
	bl	sea_feather		@
@ src/game/sea_geometry.h:76:         if(sea_feather(g->flock[i].species,(g->sea_clock/6)&1u,x,y)==' ')continue;
	cmp	r0, #32	@ tmp2560,
	beq	.L1165		@,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	cmp	r10, #0	@ scale,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	movgt	ip, #0	@ dy,
	subgt	r0, r6, #120	@ _2290, ivtmp.776,
	subgt	lr, r8, #80	@ _2275, ivtmp.782,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	ble	.L1165		@,
.L1166:
@ src/game/sea_geometry.h:78:             if(sea_in_circle(px+x*scale+dx-cx,py+y*scale+dy-SEA_CENTER_Y,r))return 1;
	add	r1, lr, ip	@ _607, _2275, dy
@ src/game/sea_geometry.h:46: static inline int sea_in_circle(int dx,int dy,int r) { return dx*dx+dy*dy<=r*r; }
	mov	r3, r1	@ _609, _607
	mul	r3, r1, r3	@ _609, _607, _609
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	mov	r2, #0	@ dx,
@ src/game/sea_geometry.h:46: static inline int sea_in_circle(int dx,int dy,int r) { return dx*dx+dy*dy<=r*r; }
	mov	r1, r3	@ _609, _609
	str	ip, [sp, #16]	@ dy, %sfp
.L1168:
@ src/game/sea_geometry.h:78:             if(sea_in_circle(px+x*scale+dx-cx,py+y*scale+dy-SEA_CENTER_Y,r))return 1;
	add	r3, r0, r2	@ _602, _2290, dx
@ src/game/sea_geometry.h:46: static inline int sea_in_circle(int dx,int dy,int r) { return dx*dx+dy*dy<=r*r; }
	mov	ip, r3	@ _610, _602
	mla	ip, r3, ip, r1	@ _610, _602, _610, _609
@ src/game/sea_geometry.h:78:             if(sea_in_circle(px+x*scale+dx-cx,py+y*scale+dy-SEA_CENTER_Y,r))return 1;
	cmp	ip, r5	@ _610, _612
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	add	r2, r2, #1	@ dx, dx,
@ src/game/sea_geometry.h:78:             if(sea_in_circle(px+x*scale+dx-cx,py+y*scale+dy-SEA_CENTER_Y,r))return 1;
	ble	.L1167		@,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	cmp	r4, r2	@ _547, dx
	bgt	.L1168		@,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	ldr	ip, [sp, #16]	@ dy, %sfp
	add	ip, ip, #1	@ dy, dy,
@ src/game/sea_geometry.h:77:         for(int dy=0;dy<scale;dy++)for(int dx=0;dx<scale;dx++)
	cmp	r4, ip	@ _547, dy
	bgt	.L1166		@,
.L1165:
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	add	r7, r7, #1	@ x, x,
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	cmp	r7, #15	@ x,
	add	r6, r6, r4	@ ivtmp.776, ivtmp.776, _547
	bne	.L1169		@,
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	mov	r1, r8	@ ivtmp.782, ivtmp.782
	add	r9, r9, #1	@ y, y,
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	cmp	r9, #8	@ y,
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	mov	r8, r10	@ scale, scale
	ldr	r2, [sp, #40]	@ ivtmp.776, %sfp
@ src/game/sea_geometry.h:75:     for(int y=0;y<8;y++)for(int x=0;x<15;x++) {
	add	r1, r1, r4	@ ivtmp.782, ivtmp.782, _547
	bne	.L1170		@,
	ldr	r9, [sp, #24]	@ _1535, %sfp
	b	.L1157		@
.L1503:
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	ldr	r3, [fp, #72]	@ _1522, g_44(D)->focus_misses
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	cmp	r3, r9	@ _1522, misses
	bhi	.L1595		@,
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	ldr	r3, [fp, #4]	@ _1523, g_44(D)->phase
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	cmp	r3, #1	@ _1523,
	beq	.L1506		@,
.L1596:
@ src/game/rules.c:510:     unsigned cue=FX_PAGE;
	mov	r1, #1	@ cue,
	b	.L1497		@
.L2074:
@ src/game/guide_rules.h:92:         if(keys&(KEY_B|KEY_R)) {g->menu_screen=screen==MENU_IMPORT?2:1;return 1;}
	cmp	r2, #0	@ _1645,
	bne	.L2107		@,
@ src/game/guide_rules.h:93:         if(keys!=(screen==MENU_IMPORT?KEY_A:KEY_START))return 0;
	cmp	r3, #9	@ screen,
	beq	.L1062		@,
@ src/game/guide_rules.h:93:         if(keys!=(screen==MENU_IMPORT?KEY_A:KEY_START))return 0;
	cmp	r4, #8	@ keys,
	bne	.L1370		@,
@ src/game/guide_rules.h:94:         if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
	ldr	r3, [fp, #384]	@ _291, g_44(D)->pause_return
@ src/game/guide_rules.h:94:         if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
	cmp	r3, #0	@ _291,
	beq	.L1370		@,
@ src/game/guide_rules.h:94:         if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
	ldr	r3, [fp, #384]	@ _292, g_44(D)->pause_return
@ src/game/guide_rules.h:94:         if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
	cmp	r3, #17	@ _292,
@ src/game/guide_rules.h:95:         g->menu_screen=screen==MENU_IMPORT?4:3;
	movne	r3, #3	@ tmp1517,
@ src/game/guide_rules.h:96:         g->save_request=((screen==MENU_IMPORT?5u:1u)<<8)|g->menu_row;
	movne	r2, #256	@ iftmp.85_294,
@ src/game/guide_rules.h:95:         g->menu_screen=screen==MENU_IMPORT?4:3;
	strne	r3, [fp, #392]	@ tmp1517, g_44(D)->menu_screen
@ src/game/guide_rules.h:94:         if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
	beq	.L1370		@,
.L1066:
@ src/game/guide_rules.h:97:         g->menu_row=0;
	mov	r1, #0	@ tmp1518,
@ src/game/guide_rules.h:96:         g->save_request=((screen==MENU_IMPORT?5u:1u)<<8)|g->menu_row;
	ldr	r3, [fp, #388]	@ _293, g_44(D)->menu_row
@ src/game/guide_rules.h:96:         g->save_request=((screen==MENU_IMPORT?5u:1u)<<8)|g->menu_row;
	orr	r3, r3, r2	@ _295, _293, iftmp.85_294
@ src/game/guide_rules.h:96:         g->save_request=((screen==MENU_IMPORT?5u:1u)<<8)|g->menu_row;
	str	r3, [fp, #396]	@ _295, g_44(D)->save_request
@ src/game/guide_rules.h:97:         g->menu_row=0;
	str	r1, [fp, #388]	@ tmp1518, g_44(D)->menu_row
@ src/game/guide_rules.h:98:         return 1;
	b	.L1382		@
.L2076:
@ src/game/guide_rules.h:52:         if (!(keys&(KEY_A|KEY_B|KEY_START|KEY_R))) return 0;
	add	r3, r3, #249	@ _758, _758,
	and	r3, r3, r4	@ _758, _758, keys
@ src/game/guide_rules.h:52:         if (!(keys&(KEY_A|KEY_B|KEY_START|KEY_R))) return 0;
	cmp	r3, #0	@ _758,
	beq	.L1370		@,
@ src/game/guide_rules.h:53:         g->focus_ticks=0;
	mov	r3, #0	@ tmp1823,
	str	r3, [fp, #60]	@ tmp1823, g_44(D)->focus_ticks
@ src/game/guide_rules.h:56:         if (g->reward_return==2u) { /* the bell, then straight onto the deck */
	ldr	r2, [fp, #644]	@ _759, g_44(D)->reward_return
@ src/game/guide_rules.h:56:         if (g->reward_return==2u) { /* the bell, then straight onto the deck */
	cmp	r2, #2	@ _759,
	beq	.L2108		@,
@ src/game/guide_rules.h:61:         g->phase=g->reward_return?ABOUT:OVERWORLD;
	ldr	r2, [fp, #644]	@ _760, g_44(D)->reward_return
@ src/game/guide_rules.h:61:         g->phase=g->reward_return?ABOUT:OVERWORLD;
	cmp	r2, #0	@ _760,
	moveq	r2, #7	@ iftmp.123_761,
	movne	r2, #17	@ iftmp.123_761,
@ src/game/guide_rules.h:61:         g->phase=g->reward_return?ABOUT:OVERWORLD;
	str	r2, [fp, #4]	@ iftmp.123_761, g_44(D)->phase
@ src/game/guide_rules.h:62:         g->reward_return=0;
	str	r3, [fp, #644]	@ tmp1823, g_44(D)->reward_return
@ src/game/guide_rules.h:63:         return 1;
	b	.L1382		@
.L2072:
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	cmp	r3, #1	@ phase,
	beq	.L1584		@,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r3, #6	@ phase,
	beq	.L1502		@,
.L2040:
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r6, #0	@ stage,
	bne	.L1503		@,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	ldr	r3, [fp, #76]	@ _341,
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r3, #0	@ _341,
	beq	.L1503		@,
.L1588:
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	mov	r1, #8	@ cue,
	b	.L1497		@
.L2078:
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	ldr	r3, [fp, #136]	@ _23, g_44(D)->map_y
@ src/game/rules.c:516:         else if(x!=g->map_x || y!=g->map_y) cue=g->start_habitat==1?FX_WATER:FX_STEP;
	ldr	r2, [sp, #8]	@ y, %sfp
	cmp	r3, r2	@ _23, y
	bne	.L1499		@,
@ src/game/rules.c:517:         else if(g->notice==MAP_NOTICE_LOCKED) cue=FX_MISS;
	ldr	r3, [fp, #300]	@ _25, g_44(D)->notice
@ src/game/rules.c:517:         else if(g->notice==MAP_NOTICE_LOCKED) cue=FX_MISS;
	cmp	r3, #1	@ _25,
	bne	.L1033		@,
.L1595:
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	mov	r1, #12	@ cue,
	b	.L1497		@
.L1354:
@ src/game/campaign.h:518:     if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
	tst	r4, #4	@ keys,
	bne	.L2109		@,
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	ldr	r3, [fp, #4]	@ _1230, g_44(D)->phase
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	cmp	r3, #3	@ _1230,
	beq	.L1357		@,
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	ldr	r3, [fp, #4]	@ _1012, g_44(D)->phase
@ src/game/campaign.h:523:     if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
	cmp	r3, #9	@ _1012,
	bne	.L1358		@,
.L1357:
@ src/game/campaign.h:524:         if (keys & KEY_B) g->phase = OVERWORLD;
	tst	r4, #2	@ keys,
	bne	.L1359		@,
.L1360:
@ src/game/campaign.h:527:         else if (keys & (page_keys|KEY_A)) {
	tst	r4, #241	@ keys,
	beq	.L1370		@,
@ src/game/campaign.h:528:             if (g->phase == JOURNAL)
	ldr	r3, [fp, #4]	@ _254, g_44(D)->phase
@ src/game/campaign.h:528:             if (g->phase == JOURNAL)
	cmp	r3, #3	@ _254,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	and	r3, r4, #96	@ _456, keys,
@ src/game/campaign.h:528:             if (g->phase == JOURNAL)
	beq	.L2110		@,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	cmp	r3, #0	@ _456,
@ src/game/campaign.h:530:             else g->badge_page = page_after(g->badge_page,keys,BADGE_PAGES);
	ldr	r3, [fp, #224]	@ _260, g_44(D)->badge_page
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	bne	.L2111		@,
@ src/game/campaign.h:200:     return index+1 == count ? 0 : index+1;
	cmp	r3, #4	@ _260,
	addne	r3, r3, #1	@, _263, _260,
	moveq	r3, #0	@, _263,
.L1368:
@ src/game/campaign.h:530:             else g->badge_page = page_after(g->badge_page,keys,BADGE_PAGES);
	str	r3, [fp, #224]	@ _263, g_44(D)->badge_page
	b	.L1382		@
.L1096:
@ src/game/expedition.h:28:     } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
	ands	r2, r4, #64	@ _357, keys,
	beq	.L1102		@,
@ src/game/expedition.h:28:     } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
	cmp	r3, #0	@ i,
@ src/game/expedition.h:28:     } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
	moveq	r3, #11	@ iftmp.89_358,
@ src/game/expedition.h:28:     } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
	subne	r3, r3, #1	@ iftmp.89_358, i,
@ src/game/expedition.h:28:     } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
	str	r3, [fp, #724]	@ iftmp.89_358, g_44(D)->crew_cursor
	b	.L1382		@
.L1391:
@ src/game/rules.c:432:                     g->message=MSG_MISS;
	mov	r3, #8	@ tmp2146,
	str	r3, [fp, #40]	@ tmp2146, g_44(D)->message
@ src/game/rules.c:433:                     if(++g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	ldr	r3, [fp, #72]	@ _86, g_44(D)->focus_misses
@ src/game/rules.c:433:                     if(++g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	add	r3, r3, #1	@ _87, _86,
@ src/game/rules.c:433:                     if(++g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	cmp	r3, #3	@ _87,
	str	r3, [fp, #72]	@ _87, g_44(D)->focus_misses
	bne	.L1382		@,
@ src/game/rules.c:433:                     if(++g->focus_misses==3) leave_observation(g,MSG_FLED,1);
	mov	r1, #9	@,
	mov	r0, fp	@, g
	bl	leave_observation.constprop.0		@
	b	.L1382		@
.L2055:
@ src/game/guide_rules.h:151:     if (g->phase==ROUTES && (keys & (KEY_START|KEY_SELECT))) {
	tst	r4, #12	@ keys,
	beq	.L1244		@,
@ src/game/guide_rules.h:154:         g->phase=(keys & KEY_START) ? TUTORIAL : WARDROBE;
	cmp	r1, #0	@ _2267,
@ src/game/guide_rules.h:152:         g->tutorial_page=0;
	mov	r3, #0	@ tmp1920,
@ src/game/guide_rules.h:154:         g->phase=(keys & KEY_START) ? TUTORIAL : WARDROBE;
	moveq	r2, #11	@ iftmp.134_838,
	movne	r2, #12	@ iftmp.134_838,
@ src/game/guide_rules.h:152:         g->tutorial_page=0;
	str	r3, [fp, #344]	@ tmp1920, g_44(D)->tutorial_page
@ src/game/guide_rules.h:153:         g->wardrobe_row=0;
	str	r3, [fp, #308]	@ tmp1920, g_44(D)->wardrobe_row
@ src/game/guide_rules.h:154:         g->phase=(keys & KEY_START) ? TUTORIAL : WARDROBE;
	str	r2, [fp, #4]	@ iftmp.134_838, g_44(D)->phase
	b	.L1382		@
.L1502:
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	ldr	r3, [fp, #4]	@ _29, g_44(D)->phase
@ src/game/rules.c:522:     else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
	cmp	r3, #4	@ _29,
	bne	.L2040		@,
	b	.L1588		@
.L1112:
@ src/game/expedition.h:193:     else if(keys&(KEY_LEFT|KEY_RIGHT)) {
	tst	r4, #48	@ keys,
	beq	.L1115		@,
@ src/game/expedition.h:195:         if(g->book_page==0) {
	ldr	r3, [fp, #736]	@ _395, g_44(D)->book_page
@ src/game/expedition.h:195:         if(g->book_page==0) {
	cmp	r3, #0	@ _395,
	and	r2, r4, #32	@ _394, keys,
	bne	.L1116		@,
	mov	r1, #39	@ ivtmp_1601,
	b	.L1119		@
.L2112:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #0	@ _396,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	subne	r3, r3, #1	@ iftmp.95_397, _396,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	moveq	r3, #38	@ iftmp.95_397,
.L1118:
@ src/game/expedition.h:197:                 g->album_cursor=book_next(g->album_cursor,SPECIES_COUNT,left);
	str	r3, [fp, #732]	@ iftmp.95_397, g_44(D)->album_cursor
@ src/game/expedition.h:198:                 if(g->photo[g->album_cursor])break;
	ldr	r3, [fp, #732]	@ _400, g_44(D)->album_cursor
@ src/game/expedition.h:198:                 if(g->photo[g->album_cursor])break;
	add	r3, r3, #252	@ tmp1569, _400,
	ldr	r3, [fp, r3, lsl #2]	@ _401, g_44(D)->photo[_400]
@ src/game/expedition.h:198:                 if(g->photo[g->album_cursor])break;
	cmp	r3, #0	@ _401,
	bne	.L1382		@,
@ src/game/expedition.h:196:             for(unsigned j=0;j<SPECIES_COUNT;j++) {
	subs	r1, r1, #1	@ ivtmp_1601, ivtmp_1601,
	beq	.L1382		@,
.L1119:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r2, #0	@ _394,
@ src/game/expedition.h:197:                 g->album_cursor=book_next(g->album_cursor,SPECIES_COUNT,left);
	ldr	r3, [fp, #732]	@ _396, g_44(D)->album_cursor
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	bne	.L2112		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	add	r3, r3, #1	@ iftmp.95_397, _396,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #39	@ iftmp.95_397,
	movcs	r3, #0	@ iftmp.95_397,
	b	.L1118		@
.L1067:
@ src/game/guide_rules.h:109:     if (screen>=3) return 0; /* waiting for the kernel */
	cmp	r3, #2	@ screen,
	bhi	.L1370		@,
@ src/game/guide_rules.h:110:     unsigned rows=screen==0?8:SAVE_SLOTS;
	cmp	r3, #0	@ screen,
	movne	r2, #4	@ iftmp.86_303,
	moveq	r2, #8	@ iftmp.86_303,
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	ands	r1, r4, #64	@ _299, keys,
	bne	.L2113		@,
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	tst	r4, #128	@ keys,
	bne	.L2114		@,
@ src/game/guide_rules.h:113:     if (keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:114:         if (screen==0) {
	cmp	r3, #0	@ screen,
	bne	.L1078		@,
@ src/game/guide_rules.h:115:             if (g->menu_row==0) g->phase=g->pause_return;
	ldr	r2, [fp, #388]	@ _313, g_44(D)->menu_row
@ src/game/guide_rules.h:115:             if (g->menu_row==0) g->phase=g->pause_return;
	cmp	r2, #0	@ _313,
@ src/game/guide_rules.h:115:             if (g->menu_row==0) g->phase=g->pause_return;
	ldreq	r3, [fp, #384]	@ _314, g_44(D)->pause_return
@ src/game/guide_rules.h:115:             if (g->menu_row==0) g->phase=g->pause_return;
	streq	r3, [fp, #4]	@ _314, g_44(D)->phase
@ src/game/guide_rules.h:115:             if (g->menu_row==0) g->phase=g->pause_return;
	beq	.L1080		@,
@ src/game/guide_rules.h:116:             else if (g->menu_row==1) {
	ldr	r2, [fp, #388]	@ _315, g_44(D)->menu_row
@ src/game/guide_rules.h:116:             else if (g->menu_row==1) {
	cmp	r2, #1	@ _315,
	beq	.L2115		@,
@ src/game/guide_rules.h:119:             else if (g->menu_row==2) { g->menu_screen=7; g->save_request=(4u<<8); }
	ldr	r2, [fp, #388]	@ _318, g_44(D)->menu_row
@ src/game/guide_rules.h:119:             else if (g->menu_row==2) { g->menu_screen=7; g->save_request=(4u<<8); }
	cmp	r2, #2	@ _318,
	beq	.L2116		@,
@ src/game/guide_rules.h:120:             else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
	ldr	r2, [fp, #388]	@ _319, g_44(D)->menu_row
@ src/game/guide_rules.h:120:             else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
	cmp	r2, #3	@ _319,
	beq	.L2117		@,
@ src/game/guide_rules.h:121:             else if (g->menu_row==4) { open_gifts(g,0); return 1; }
	ldr	r2, [fp, #388]	@ _320, g_44(D)->menu_row
@ src/game/guide_rules.h:121:             else if (g->menu_row==4) { open_gifts(g,0); return 1; }
	cmp	r2, #4	@ _320,
	beq	.L2118		@,
@ src/game/guide_rules.h:122:             else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
	ldr	r3, [fp, #388]	@ _321, g_44(D)->menu_row
@ src/game/guide_rules.h:122:             else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
	cmp	r3, #5	@ _321,
@ src/game/guide_rules.h:122:             else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
	ldreq	r3, [fp, #364]	@ _322, g_44(D)->audio_off
@ src/game/guide_rules.h:122:             else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
	eoreq	r3, r3, #1	@ _323, _322,
	streq	r3, [fp, #364]	@ _323,
@ src/game/guide_rules.h:122:             else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
	beq	.L1080		@,
@ src/game/guide_rules.h:123:             else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
	ldr	r3, [fp, #388]	@ _324, g_44(D)->menu_row
@ src/game/guide_rules.h:123:             else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
	cmp	r3, #6	@ _324,
@ src/game/guide_rules.h:124:             else { g->menu_screen=3; g->save_request=(3u<<8); } /* quit resets the ROM */
	movne	r3, #3	@ tmp1537,
	strne	r3, [fp, #392]	@ tmp1537, g_44(D)->menu_screen
@ src/game/guide_rules.h:124:             else { g->menu_screen=3; g->save_request=(3u<<8); } /* quit resets the ROM */
	movne	r3, #768	@ tmp1538,
@ src/game/guide_rules.h:123:             else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
	ldreq	r3, [fp, #364]	@ _325, g_44(D)->audio_off
@ src/game/guide_rules.h:123:             else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
	eoreq	r3, r3, #2	@ _326, _325,
	streq	r3, [fp, #364]	@ _326,
@ src/game/guide_rules.h:124:             else { g->menu_screen=3; g->save_request=(3u<<8); } /* quit resets the ROM */
	strne	r3, [fp, #396]	@ tmp1538,
.L1080:
@ src/game/guide_rules.h:134:         if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
	ldr	r3, [fp, #388]	@ _339, g_44(D)->menu_row
@ src/game/guide_rules.h:134:         if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
	cmp	r3, #5	@ _339,
	beq	.L1382		@,
@ src/game/guide_rules.h:134:         if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
	ldr	r3, [fp, #388]	@ _340, g_44(D)->menu_row
@ src/game/guide_rules.h:134:         if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
	cmp	r3, #6	@ _340,
	beq	.L1382		@,
.L1091:
@ src/game/guide_rules.h:134:         if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
	mov	r3, #0	@ tmp1552,
	str	r3, [fp, #388]	@ tmp1552, g_44(D)->menu_row
	b	.L1382		@
.L2056:
@ src/game/guide_rules.h:158:         if(g->menu_screen==8 && (keys&(KEY_A|KEY_B|KEY_START|KEY_R))) {
	ldr	r3, [fp, #392]	@ _840, g_44(D)->menu_screen
@ src/game/guide_rules.h:158:         if(g->menu_screen==8 && (keys&(KEY_A|KEY_B|KEY_START|KEY_R))) {
	cmp	r3, #8	@ _840,
	bne	.L1247		@,
@ src/game/guide_rules.h:158:         if(g->menu_screen==8 && (keys&(KEY_A|KEY_B|KEY_START|KEY_R))) {
	ldr	r3, .L2153+28	@ _841,
	and	r3, r3, r4	@ _841, _841, keys
@ src/game/guide_rules.h:158:         if(g->menu_screen==8 && (keys&(KEY_A|KEY_B|KEY_START|KEY_R))) {
	cmp	r3, #0	@ _841,
	bne	.L2119		@,
.L1247:
@ src/game/reward.h:185:     if (g->reward_flags&(1u<<0)) n++;
	ldr	r3, [fp, #368]	@ _974, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:186:     if (g->reward_flags&(1u<<3)) n++;
	ldr	r2, [fp, #368]	@ _976, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:186:     if (g->reward_flags&(1u<<3)) n++;
	tst	r2, #8	@ _976,
@ src/game/reward.h:187:     if (g->reward_flags&(1u<<7)) n++;
	ldr	r2, [fp, #368]	@ _980, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:185:     if (g->reward_flags&(1u<<0)) n++;
	and	r3, r3, #1	@ _975, _974,
@ src/game/reward.h:185:     if (g->reward_flags&(1u<<0)) n++;
	addeq	r3, r3, #1	@ n, _975,
@ src/game/reward.h:186:     if (g->reward_flags&(1u<<3)) n++;
	addne	r3, r3, #2	@ n, _975,
@ src/game/reward.h:187:     if (g->reward_flags&(1u<<7)) n++;
	tst	r2, #128	@ _980,
	bne	.L2120		@,
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	ldr	r2, [fp, #368]	@ _984, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	lsr	r2, r2, #9	@ tmp1929, _984,
	and	r2, r2, #1	@ tmp1931, tmp1929,
@ src/game/guide_rules.h:163:         if (reward_pin_count(g)>1) rows++;
	cmp	r3, #1	@ n,
	orrne	r2, r2, #1	@,, _1001, tmp1931
	add	r2, r2, #5	@ rows, _1001,
.L1251:
@ src/game/reward.h:194:     if (g->reward_flags&(1u<<2)) n++;
	ldr	r3, [fp, #368]	@ _989, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:193:     unsigned n=1;
	tst	r3, #4	@ _989,
@ src/game/reward.h:195:     if (g->reward_flags&(1u<<5)) n++;
	ldr	r3, [fp, #368]	@ _991, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:193:     unsigned n=1;
	movne	r1, #2	@ n,
	moveq	r1, #1	@ n,
@ src/game/reward.h:195:     if (g->reward_flags&(1u<<5)) n++;
	tst	r3, #32	@ _991,
@ src/game/reward.h:196:     if (g->reward_flags&(1u<<8)) n++;
	ldr	r3, [fp, #368]	@ _496,
@ src/game/reward.h:195:     if (g->reward_flags&(1u<<5)) n++;
	bne	.L1254		@,
@ src/game/reward.h:196:     if (g->reward_flags&(1u<<8)) n++;
	tst	r3, #256	@ _995,
	bne	.L1254		@,
@ src/game/reward.h:197:     if (g->reward_flags&(1u<<10)) n++;
	ldr	r3, [fp, #368]	@ _999, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:197:     if (g->reward_flags&(1u<<10)) n++;
	lsr	r3, r3, #10	@ tmp1940, _999,
@ src/game/guide_rules.h:164:         if (reward_filter_count(g)>1) rows++;
	cmp	r1, #1	@ n,
	orrne	r3, r3, #1	@,, tmp1948, tmp1940
	tst	r3, #1	@ tmp1948,
	bne	.L1256		@,
.L1257:
@ src/game/guide_rules.h:165:         if (keys & (KEY_A|KEY_START)) {
	ands	r3, r4, #9	@ _846, keys,
	bne	.L2121		@,
@ src/game/guide_rules.h:168:         } else if (keys & KEY_B) { /* skip the fitting and walk out as you are */
	tst	r4, #2	@ keys,
	bne	.L2122		@,
@ src/game/guide_rules.h:171:         } else if (keys & (KEY_UP|KEY_DOWN)) {
	tst	r4, #192	@ keys,
	bne	.L2123		@,
@ src/game/guide_rules.h:173:         } else if (keys & (KEY_LEFT|KEY_RIGHT)) {
	tst	r4, #48	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:175:             switch(g->wardrobe_row) {
	ldr	r2, [fp, #308]	@ _863, g_44(D)->wardrobe_row
@ src/game/guide_rules.h:175:             switch(g->wardrobe_row) {
	ldr	r1, .L2153+32	@ tmp1955,
	and	r3, r4, #32	@ _861, keys,
	cmp	r2, #6	@ _863,
	bhi	.L1382		@
	ldrb	r1, [r1, r2]	@ tmp2592, tmp1955, _863
	add	pc, pc, r1, lsl #2	@ tmp2592
.Lrtx1268:
	nop	
	.section	.rodata
.L1268:
	.byte	(.L1274-.Lrtx1268-4)/4
	.byte	(.L1273-.Lrtx1268-4)/4
	.byte	(.L1272-.Lrtx1268-4)/4
	.byte	(.L1271-.Lrtx1268-4)/4
	.byte	(.L1270-.Lrtx1268-4)/4
	.byte	(.L1269-.Lrtx1268-4)/4
	.byte	(.L1267-.Lrtx1268-4)/4
	.text
	.p2align 2
.L1267:
@ src/game/guide_rules.h:185:             case 6: g->filter=reward_cycle_value(g,g->filter,2,back); break;
	mov	r2, #2	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:185:             case 6: g->filter=reward_cycle_value(g,g->filter,2,back); break;
	ldr	r1, [fp, #372]	@ _893, g_44(D)->filter
@ src/game/guide_rules.h:185:             case 6: g->filter=reward_cycle_value(g,g->filter,2,back); break;
	bl	reward_cycle_value		@
@ src/game/guide_rules.h:185:             case 6: g->filter=reward_cycle_value(g,g->filter,2,back); break;
	str	r0, [fp, #372]	@ _894, g_44(D)->filter
	b	.L1382		@
.L1269:
@ src/game/reward.h:185:     if (g->reward_flags&(1u<<0)) n++;
	ldr	r2, [fp, #368]	@ _1004, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:186:     if (g->reward_flags&(1u<<3)) n++;
	ldr	r1, [fp, #368]	@ _1006, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:186:     if (g->reward_flags&(1u<<3)) n++;
	tst	r1, #8	@ _1006,
	bne	.L1287		@,
@ src/game/reward.h:187:     if (g->reward_flags&(1u<<7)) n++;
	ldr	r1, [fp, #368]	@ _1010, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:187:     if (g->reward_flags&(1u<<7)) n++;
	tst	r1, #128	@ _1010,
	bne	.L1290		@,
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	ldr	r1, [fp, #368]	@ _1014, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:185:     if (g->reward_flags&(1u<<0)) n++;
	and	r2, r2, #1	@ _1005, _1004,
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	and	r1, r1, #512	@ _1015, _1014,
@ src/game/guide_rules.h:182:                 if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
	orrs	r2, r2, r1	@ tmp2593, _1005, _1015
	bne	.L1291		@,
@ src/game/guide_rules.h:183:                 else g->filter=reward_cycle_value(g,g->filter,2,back);
	mov	r2, #2	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:183:                 else g->filter=reward_cycle_value(g,g->filter,2,back);
	ldr	r1, [fp, #372]	@ _891, g_44(D)->filter
@ src/game/guide_rules.h:183:                 else g->filter=reward_cycle_value(g,g->filter,2,back);
	bl	reward_cycle_value		@
@ src/game/guide_rules.h:183:                 else g->filter=reward_cycle_value(g,g->filter,2,back);
	str	r0, [fp, #372]	@ _892, g_44(D)->filter
	b	.L1382		@
.L1270:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _861,
@ src/game/guide_rules.h:180:             case 4: g->pants=wardrobe_turn(g->pants,4,back); break;
	ldr	r3, [fp, #328]	@ _884, g_44(D)->pants
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	bne	.L2124		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r3, #3	@ _884,
	addne	r3, r3, #1	@, _886, _884,
	moveq	r3, #0	@, _886,
.L1286:
@ src/game/guide_rules.h:180:             case 4: g->pants=wardrobe_turn(g->pants,4,back); break;
	str	r3, [fp, #328]	@ _886, g_44(D)->pants
	b	.L1382		@
.L1272:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _861,
@ src/game/guide_rules.h:178:             case 2: g->hat=wardrobe_turn(g->hat,3,back); break;
	ldr	r3, [fp, #320]	@ _872, g_44(D)->hat
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	bne	.L2125		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r3, #2	@ _872,
	addne	r2, r3, #1	@, _863, _872,
	moveq	r2, #0	@, _863,
.L1280:
@ src/game/guide_rules.h:178:             case 2: g->hat=wardrobe_turn(g->hat,3,back); break;
	str	r2, [fp, #320]	@ _863, g_44(D)->hat
	b	.L1382		@
.L1273:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _861,
@ src/game/guide_rules.h:177:             case 1: g->hair=wardrobe_turn(g->hair,3,back); break;
	ldr	r3, [fp, #316]	@ _868, g_44(D)->hair
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	bne	.L2126		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r3, #2	@ _868,
	addne	r3, r3, #1	@, _870, _868,
	moveq	r3, #0	@, _870,
.L1278:
@ src/game/guide_rules.h:177:             case 1: g->hair=wardrobe_turn(g->hair,3,back); break;
	str	r3, [fp, #316]	@ _870, g_44(D)->hair
	b	.L1382		@
.L1274:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _861,
@ src/game/guide_rules.h:176:             case 0: g->gender=wardrobe_turn(g->gender,2,back); break;
	ldr	r3, [fp, #312]	@ _864, g_44(D)->gender
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	bne	.L2127		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r3, #1	@ _864,
	addne	r3, r3, #1	@, _866, _864,
	moveq	r3, #0	@, _866,
.L1276:
@ src/game/guide_rules.h:176:             case 0: g->gender=wardrobe_turn(g->gender,2,back); break;
	str	r3, [fp, #312]	@ _866, g_44(D)->gender
	b	.L1382		@
.L1271:
@ src/game/guide_rules.h:179:             case 3: g->shirt=wardrobe_turn(g->shirt,reward_shirt_unlocked(g)?5:4,back); break;
	ldr	r2, [fp, #324]	@ _876, g_44(D)->shirt
@ src/game/reward.h:245:     return (g->reward_flags&(1u<<4))!=0;
	ldr	r1, [fp, #368]	@ _877, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/guide_rules.h:179:             case 3: g->shirt=wardrobe_turn(g->shirt,reward_shirt_unlocked(g)?5:4,back); break;
	tst	r1, #16	@ _877,
	moveq	r1, #4	@ iftmp.139_880,
	movne	r1, #5	@ iftmp.139_880,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _861,
	bne	.L2128		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	add	r3, r2, #1	@ _882, _876,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r1, r3	@ iftmp.139_880, _882
	moveq	r3, #0	@ _882,
.L1284:
@ src/game/guide_rules.h:179:             case 3: g->shirt=wardrobe_turn(g->shirt,reward_shirt_unlocked(g)?5:4,back); break;
	str	r3, [fp, #324]	@ _882, g_44(D)->shirt
	b	.L1382		@
.L1584:
@ src/game/rules.c:521:     else if(g->phase==FRAMING && phase==PLAY) cue=FX_WINGS;
	mov	r1, #5	@ cue,
	b	.L1497		@
.L2082:
@ src/game/campaign.h:439:         g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	ldr	r1, [fp, #624]	@ _505, g_44(D)->sea_pan
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	ldr	r3, [fp, #432]	@ _508, MEM[(const volatile struct GameState *)g_44(D)].scope
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	cmp	r3, #0	@ _508,
	mvneq	r2, #21	@ iftmp.41_513,
	mvnne	r2, #35	@ iftmp.41_513,
@ src/game/campaign.h:438:         int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	lsr	r3, r4, #5	@ tmp1622, keys,
	and	r3, r3, #1	@ _502, tmp1622,
@ src/game/campaign.h:438:         int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	lsl	r0, r4, #27	@ _499, keys,
@ src/game/campaign.h:438:         int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
	rsb	r3, r3, r0, lsr #31	@ dx_504, _502, _499,
@ src/game/campaign.h:439:         g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	add	r3, r3, r3, lsl #1	@ _506, dx_504, dx_504,
@ src/game/campaign.h:439:         g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	add	r3, r1, r3, lsl #1	@ _507, _505, _506,
@ src/game/sea_geometry.h:47: static inline int sea_radius(const volatile GameState *g) { return g->scope?SEA_MONOC_R:SEA_BINOC_R; }
	moveq	r1, #70	@ prephitmp_1094,
	movne	r1, #84	@ prephitmp_1094,
@ src/game/sea_geometry.h:50:     return pan<lo?lo:(pan>hi?hi:pan);
	cmp	r3, r2	@ _507, iftmp.41_513
	blt	.L1155		@,
@ src/game/sea_geometry.h:50:     return pan<lo?lo:(pan>hi?hi:pan);
	cmp	r3, r1	@ _507, prephitmp_1094
	movlt	r2, r3	@ iftmp.41_513, _507
	movge	r2, r1	@ iftmp.41_513, prephitmp_1094
.L1155:
@ src/game/campaign.h:439:         g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
	str	r2, [fp, #624]	@ iftmp.41_513, g_44(D)->sea_pan
@ src/game/campaign.h:440:         return 1;
	b	.L1382		@
.L1144:
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	cmp	r0, #0	@ _2201,
	bne	.L2129		@,
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	tst	r4, #32	@ keys,
	beq	.L1141		@,
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	cmp	r1, #0	@ page,
	beq	.L1146		@,
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	sub	r2, r1, #1	@ iftmp.97_484, page,
.L1148:
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	lsl	r2, r2, #2	@ _485, iftmp.97_484,
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	str	r2, [fp, #724]	@ _485, g_44(D)->crew_cursor
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	b	.L1382		@
.L2077:
@ src/game/guide_rules.h:66:         if (g->menu_screen==GIFTS_FROM_ATLAS) g->phase=JOURNAL;
	ldr	r3, [fp, #392]	@ _763, g_44(D)->menu_screen
@ src/game/guide_rules.h:66:         if (g->menu_screen==GIFTS_FROM_ATLAS) g->phase=JOURNAL;
	cmp	r3, #8	@ _763,
@ src/game/guide_rules.h:66:         if (g->menu_screen==GIFTS_FROM_ATLAS) g->phase=JOURNAL;
	moveq	r3, #3	@ tmp1828,
	streq	r3, [fp, #4]	@ tmp1828,
@ src/game/guide_rules.h:66:         if (g->menu_screen==GIFTS_FROM_ATLAS) g->phase=JOURNAL;
	beq	.L1211		@,
@ src/game/guide_rules.h:67:         else if (g->menu_screen==GIFTS_FROM_ROUTES) g->phase=ROUTES;
	ldr	r3, [fp, #392]	@ _764, g_44(D)->menu_screen
@ src/game/guide_rules.h:67:         else if (g->menu_screen==GIFTS_FROM_ROUTES) g->phase=ROUTES;
	cmp	r3, #9	@ _764,
@ src/game/guide_rules.h:67:         else if (g->menu_screen==GIFTS_FROM_ROUTES) g->phase=ROUTES;
	moveq	r3, #10	@ tmp1829,
@ src/game/guide_rules.h:68:         else g->phase=PAUSE;
	movne	r3, #13	@ tmp1830,
	str	r3, [fp, #4]	@ tmp1830,
.L1211:
@ src/game/guide_rules.h:69:         g->menu_row=g->phase==PAUSE ? 4 : 0;
	ldr	r3, [fp, #4]	@ _765, g_44(D)->phase
@ src/game/guide_rules.h:69:         g->menu_row=g->phase==PAUSE ? 4 : 0;
	sub	r2, r3, #13	@, _765,
	rsbs	r3, r2, #0	@ _988,,
	adc	r3, r3, r2	@ _988, _988,
@ src/game/guide_rules.h:70:         g->menu_screen=0;
	mov	r2, #0	@ tmp1833,
@ src/game/guide_rules.h:69:         g->menu_row=g->phase==PAUSE ? 4 : 0;
	lsl	r3, r3, #2	@ _774, _988,
@ src/game/guide_rules.h:69:         g->menu_row=g->phase==PAUSE ? 4 : 0;
	str	r3, [fp, #388]	@ _774, g_44(D)->menu_row
@ src/game/guide_rules.h:70:         g->menu_screen=0;
	str	r2, [fp, #392]	@ tmp1833, g_44(D)->menu_screen
@ src/game/guide_rules.h:71:         return 1;
	b	.L1382		@
.L2106:
@ src/game/campaign.h:171:     if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
	mov	r3, #7	@ tmp1848,
	str	r3, [fp, #236]	@ tmp1848,
@ src/game/campaign.h:171:     if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
	ldr	r3, [fp, #424]	@ _783,
@ src/game/campaign.h:171:     if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
	str	r3, [fp, #428]	@ _783,
	b	.L1214		@
.L1485:
@ src/game/rules.c:461:     } else if(keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1382		@,
@ src/game/rules.c:462:         id=g->habitat*3+g->selection;
	ldr	r2, [fp, #8]	@ _137, g_44(D)->habitat
@ src/game/rules.c:462:         id=g->habitat*3+g->selection;
	ldr	r3, [fp, #12]	@ _139, g_44(D)->selection
@ src/game/rules.c:462:         id=g->habitat*3+g->selection;
	add	r2, r2, r2, lsl #1	@ _138, _137, _137,
@ src/game/rules.c:462:         id=g->habitat*3+g->selection;
	add	r2, r2, r3	@ id, _138, _139
@ src/game/rules.c:463:         if (g->flock_ticks) { /* a passing flock: snap it for a bonus */
	ldr	r3, [fp, #280]	@ _141, g_44(D)->flock_ticks
@ src/game/rules.c:463:         if (g->flock_ticks) { /* a passing flock: snap it for a bonus */
	cmp	r3, #0	@ _141,
	bne	.L2130		@,
@ src/game/rules.c:470:         if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
	mov	r1, #1	@ tmp2411,
@ src/game/rules.c:470:         if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
	ldr	r3, [fp, #32]	@ _144, g_44(D)->seen
@ src/game/rules.c:470:         if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
	ands	r3, r3, r1, lsl r2	@, tmp2607, _144, tmp2411,
@ src/game/rules.c:470:         if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
	movne	r3, #2	@ tmp2413,
	strne	r3, [fp, #40]	@ tmp2413, g_44(D)->message
@ src/game/rules.c:470:         if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
	bne	.L1382		@,
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r0, .L2155	@ tmp2520,
	mov	r1, #24	@ tmp2425,
	mov	ip, r0	@ tmp2426, tmp2520
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r3, [fp, #124]	@ _147, g_44(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp2418, _147, _147,
	add	r3, r0, r3	@ tmp2419, tmp2520, tmp2418
	add	r3, r3, r2	@ tmp2420, tmp2419, id
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _149, visits[_147][id_140]
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	mla	ip, r1, r3, ip	@ tmp2426, tmp2425, _149, tmp2426
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r3, [ip, #412]	@ birds[_149].cost, birds[_149].cost
	cmp	r3, #3	@ birds[_149].cost,
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	str	r0, [sp, #16]	@ tmp2520, %sfp
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	bne	.L1489		@,
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r3, [fp, #124]	@ _151, g_44(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp2433, _151, _151,
	add	r3, r0, r3	@ tmp2434, tmp2520, tmp2433
	add	r3, r3, r2	@ tmp2435, tmp2434, id
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _153, visits[_151][id_140]
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	mla	r0, r1, r3, r0	@ tmp2441, tmp2425, _153, tmp2441
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r3, [fp, #24]	@ _155, g_44(D)->time
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	ldr	r2, [r0, #420]	@ birds[_153].preferred, birds[_153].preferred
	cmp	r2, r3	@ birds[_153].preferred, _155
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	movne	r3, #4	@ tmp2444,
	strne	r3, [fp, #40]	@ tmp2444, g_44(D)->message
@ src/game/rules.c:471:         if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
	bne	.L1382		@,
.L1489:
@ src/game/rules.c:472:         if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
	mov	r0, fp	@, g
	bl	rules_cost		@
@ src/game/rules.c:472:         if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
	ldr	r3, [fp, #16]	@ _157, g_44(D)->energy
@ src/game/rules.c:472:         if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
	cmp	r0, r3	@ tmp2585, _157
@ src/game/rules.c:472:         if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
	movhi	r3, #3	@ tmp2445,
	strhi	r3, [fp, #40]	@ tmp2445, g_44(D)->message
@ src/game/rules.c:472:         if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
	bhi	.L1382		@,
@ src/game/rules.c:474:         g->idle_ticks=0;
	mov	r3, #0	@ tmp2446,
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	mov	r2, #193	@ tmp2452,
@ src/game/rules.c:474:         g->idle_ticks=0;
	str	r3, [fp, #356]	@ tmp2446, g_44(D)->idle_ticks
@ src/game/rules.c:475:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r1, [fp, #88]	@ _158, g_44(D)->random_state
@ src/game/rules.c:475:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r0, .L2155+4	@ tmp2448,
@ src/game/rules.c:475:         g->random_state=g->random_state*1664525u+1013904223u;
	ldr	r3, .L2155+8	@ tmp2449,
	mla	r3, r0, r1, r3	@ _160, tmp2448, _158, _160
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	mov	r1, #81	@ tmp2457,
@ src/game/rules.c:475:         g->random_state=g->random_state*1664525u+1013904223u;
	str	r3, [fp, #88]	@ _160, g_44(D)->random_state
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	ldr	r3, [fp, #88]	@ _161, g_44(D)->random_state
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	lsr	r3, r3, #16	@ _162, _161,
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	mul	r3, r2, r3	@ _163, tmp2452, _163
@ src/game/field_activity.h:67:     return !!(g->region_seen[g->region]&(1u<<slot));
	mov	r2, #1	@ tmp2465,
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	lsr	r3, r3, #16	@ _164, _163,
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	sub	r3, r3, #96	@ _166, _164,
@ src/game/rules.c:476:         g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
	str	r3, [fp, #100]	@ _166, g_44(D)->bird_x
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	ldr	r3, [fp, #88]	@ _167, g_44(D)->random_state
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	lsl	r3, r3, #16	@ _168, _167,
	lsr	r3, r3, #16	@ _168, _168,
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	mul	r3, r1, r3	@ _169, tmp2457, _169
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	lsr	r3, r3, #16	@ _170, _169,
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	sub	r3, r3, #40	@ _172, _170,
@ src/game/rules.c:477:         g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
	str	r3, [fp, #104]	@ _172, g_44(D)->bird_y
@ src/game/field_activity.h:66:     unsigned slot=g->habitat*3+g->selection;
	ldr	r1, [fp, #8]	@ _1467, MEM[(const volatile struct GameState *)g_44(D)].habitat
@ src/game/field_activity.h:66:     unsigned slot=g->habitat*3+g->selection;
	ldr	r3, [fp, #12]	@ _1469, MEM[(const volatile struct GameState *)g_44(D)].selection
@ src/game/field_activity.h:66:     unsigned slot=g->habitat*3+g->selection;
	add	r1, r1, r1, lsl r2	@ _1468, _1467, _1467,
@ src/game/field_activity.h:66:     unsigned slot=g->habitat*3+g->selection;
	add	r1, r1, r3	@ slot_1470, _1468, _1469
@ src/game/field_activity.h:67:     return !!(g->region_seen[g->region]&(1u<<slot));
	ldr	r3, [fp, #124]	@ _1471, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/field_activity.h:67:     return !!(g->region_seen[g->region]&(1u<<slot));
	add	r3, r3, #38	@ tmp2459, _1471,
	ldr	r3, [fp, r3, lsl #2]	@ _1472, MEM[(const volatile struct GameState *)g_44(D)].region_seen[_1471]
@ src/game/field_activity.h:74:     if(!field_familiar(g)) return;
	ands	r3, r3, r2, lsl r1	@, _1474, _1472, tmp2465,
@ src/game/field_activity.h:73:     *x=0;*y=0;
	moveq	r2, r3	@ camera_x, camera_y
@ src/game/field_activity.h:74:     if(!field_familiar(g)) return;
	beq	.L1491		@,
@ src/game/field_activity.h:75:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r3, [fp, #124]	@ _1475, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/field_activity.h:75:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [fp, #8]	@ _1476, MEM[(const volatile struct GameState *)g_44(D)].habitat
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r3, lsl #3	@ tmp2470, _1475, _1475,
	add	r2, r2, r2, lsl #1	@ tmp2473, _1476, _1476,
	add	r3, r3, r2	@ tmp2474, tmp2470, tmp2473
	ldr	r2, [sp, #16]	@ tmp2520, %sfp
	add	r3, r2, r3	@ tmp2475, tmp2520, tmp2474
@ src/game/field_activity.h:75:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [fp, #12]	@ _1478, MEM[(const volatile struct GameState *)g_44(D)].selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r3, r3, r2	@ tmp2476, tmp2475, _1478
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _1481, visits[_1475][_1479]
@ src/game/field_activity.h:76:     int offset=((id+g->day)&1u)?28:-28;
	ldr	r2, [fp, #20]	@ _1482, MEM[(const volatile struct GameState *)g_44(D)].day
@ src/game/field_activity.h:76:     int offset=((id+g->day)&1u)?28:-28;
	add	r3, r3, r2	@ _1483, _1481, _1482
@ src/game/field_activity.h:76:     int offset=((id+g->day)&1u)?28:-28;
	tst	r3, #1	@ _1483,
	mvneq	r3, #27	@ iftmp.172_1486,
	movne	r3, #28	@ iftmp.172_1486,
@ src/game/field_activity.h:77:     *x=g->bird_x-offset;
	ldr	r2, [fp, #100]	@ _1485, MEM[(const volatile struct GameState *)g_44(D)].bird_x
@ src/game/field_activity.h:77:     *x=g->bird_x-offset;
	sub	r2, r2, r3	@ camera_x, _1485, iftmp.172_1486
@ src/game/field_activity.h:78:     *y=g->bird_y+6;
	ldr	r3, [fp, #104]	@ _1488, MEM[(const volatile struct GameState *)g_44(D)].bird_y
@ src/game/field_activity.h:78:     *y=g->bird_y+6;
	add	r3, r3, #6	@ camera_y, _1488,
.L1491:
@ src/game/rules.c:480:         g->encounter_ticks=g->trail_solved=0;
	mov	r1, #0	@ tmp2482,
	str	r1, [fp, #768]	@ tmp2482, g_44(D)->trail_solved
@ src/game/rules.c:480:         g->encounter_ticks=g->trail_solved=0;
	str	r1, [fp, #836]	@ tmp2482, g_44(D)->encounter_ticks
@ src/game/rules.c:481:         if(g->trail_mode) {
	ldr	r1, [fp, #764]	@ _173, g_44(D)->trail_mode
@ src/game/rules.c:481:         if(g->trail_mode) {
	cmp	r1, #0	@ _173,
	beq	.L1493		@,
@ src/game/rules.c:482:             camera_x=g->bird_x+((g->random_state&1)?108:-108);
	ldr	r2, [fp, #100]	@ _174, g_44(D)->bird_x
@ src/game/rules.c:482:             camera_x=g->bird_x+((g->random_state&1)?108:-108);
	ldr	r3, [fp, #88]	@ _175, g_44(D)->random_state
@ src/game/rules.c:482:             camera_x=g->bird_x+((g->random_state&1)?108:-108);
	tst	r3, #1	@ _175,
	mvneq	r3, #107	@ iftmp.74_177,
	movne	r3, #108	@ iftmp.74_177,
@ src/game/rules.c:482:             camera_x=g->bird_x+((g->random_state&1)?108:-108);
	add	r2, r2, r3	@ camera_x, _174, iftmp.74_177
@ src/game/rules.c:483:             camera_y=g->bird_y+6;
	ldr	r3, [fp, #104]	@ _179, g_44(D)->bird_y
@ src/game/rules.c:483:             camera_y=g->bird_y+6;
	add	r3, r3, #6	@ camera_y, _179,
.L1493:
@ src/game/rules.c:485:         g->camera_x=camera_x;g->camera_y=camera_y;
	str	r2, [fp, #108]	@ camera_x, g_44(D)->camera_x
@ src/game/rules.c:485:         g->camera_x=camera_x;g->camera_y=camera_y;
	str	r3, [fp, #112]	@ camera_y, g_44(D)->camera_y
@ src/game/rules.c:486:         g->phase=PAN;
	mov	r3, #16	@ tmp2485,
	str	r3, [fp, #4]	@ tmp2485, g_44(D)->phase
@ src/game/rules.c:487:         g->message=MSG_FOCUS;
	mov	r3, #7	@ tmp2486,
	str	r3, [fp, #40]	@ tmp2486, g_44(D)->message
	b	.L1382		@
.L1237:
@ src/game/campaign.h:428:     if (keys & KEY_R) {
	cmp	r2, #0	@ _1,
	beq	.L1370		@,
@ src/game/campaign.h:429:         g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r3, [fp, #384]	@ _823, g_44(D)->pause_return
@ src/game/campaign.h:429:         g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r3, [fp, #388]	@ _823, g_44(D)->menu_row
@ src/game/campaign.h:429:         g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r3, #7	@ tmp1901,
	str	r3, [fp, #392]	@ tmp1901, g_44(D)->menu_screen
@ src/game/campaign.h:429:         g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r3, #1024	@ tmp1902,
	str	r3, [fp, #396]	@ tmp1902, g_44(D)->save_request
@ src/game/campaign.h:429:         g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r3, #13	@ tmp1903,
	str	r3, [fp, #4]	@ tmp1903, g_44(D)->phase
@ src/game/campaign.h:430:         return 1;
	b	.L1382		@
.L2054:
@ src/game/guide_rules.h:146:         g->cheat_step=0;
	str	r3, [fp, #236]	@ _833, g_44(D)->cheat_step
@ src/game/guide_rules.h:147:         g->wardrobe_row=0;
	str	r3, [fp, #308]	@ _833, g_44(D)->wardrobe_row
@ src/game/guide_rules.h:148:         g->phase=WARDROBE;
	mov	r3, #11	@ tmp1918,
	str	r3, [fp, #4]	@ tmp1918, g_44(D)->phase
	b	.L1382		@
.L2057:
@ src/game/guide_rules.h:191:         if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
	cmp	r1, #0	@ _2267,
	bne	.L1294		@,
@ src/game/guide_rules.h:191:         if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
	ldr	r3, [fp, #344]	@ _897, g_44(D)->tutorial_page
@ src/game/guide_rules.h:191:         if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
	cmp	r3, #5	@ _897,
	beq	.L2131		@,
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	tst	r4, #2	@ keys,
	beq	.L1299		@,
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	ldr	r3, [fp, #344]	@ _900, g_44(D)->tutorial_page
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	cmp	r3, #0	@ _900,
	beq	.L1515		@,
@ src/game/guide_rules.h:198:         } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
	tst	r4, #17	@ keys,
	bne	.L1301		@,
.L1302:
@ src/game/guide_rules.h:199:         else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
	ldr	r3, [fp, #344]	@ _905, g_44(D)->tutorial_page
@ src/game/guide_rules.h:199:         else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
	cmp	r3, #0	@ _905,
	beq	.L1370		@,
@ src/game/guide_rules.h:199:         else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
	ldr	r3, [fp, #344]	@ _906, g_44(D)->tutorial_page
@ src/game/guide_rules.h:199:         else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
	sub	r3, r3, #1	@ _907, _906,
	str	r3, [fp, #344]	@ _907, g_44(D)->tutorial_page
	b	.L1382		@
.L2052:
@ src/game/campaign.h:396:     if (keys & (KEY_UP|KEY_DOWN)) {
	tst	r4, #192	@ keys,
	beq	.L1236		@,
	and	r3, r4, #64	@ _815, keys,
	b	.L1518		@
.L1254:
@ src/game/reward.h:197:     if (g->reward_flags&(1u<<10)) n++;
	ldr	r3, [fp, #368]	@ _2192, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
.L1256:
@ src/game/guide_rules.h:164:         if (reward_filter_count(g)>1) rows++;
	add	r2, r2, #1	@ rows, rows,
	b	.L1257		@
.L1401:
@ src/game/expedition.h:144:     remember_photo(g,id,pose,gold?3:g->focus_misses?1:2);
	ldr	r2, [fp, #72]	@ _1348, g_44(D)->focus_misses
@ src/game/expedition.h:143:     int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
	cmp	r2, #0	@ _1348,
	mov	r2, #0	@ iftmp.156_1368,
	moveq	r3, #2	@ iftmp.157_1350,
	str	r2, [sp, #32]	@ iftmp.156_1368, %sfp
	b	.L1402		@
.L2105:
@ src/game/campaign.h:170:     if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
	tst	r4, #32	@ keys,
	bne	.L1222		@,
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	tst	r4, #16	@ keys,
	beq	.L1225		@,
@ src/game/campaign.h:186:         g->cheat_step = step;
	mov	r3, #6	@ tmp1845,
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	ldr	r0, [fp, #424]	@ _402, g_44(D)->game_ticks
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	str	r0, [fp, #428]	@ _402, g_44(D)->cheat_ticks
@ src/game/campaign.h:186:         g->cheat_step = step;
	str	r3, [fp, #236]	@ tmp1845, g_44(D)->cheat_step
	b	.L1214		@
.L1102:
@ src/game/expedition.h:29:     else if(keys&KEY_DOWN) g->crew_cursor=i<11?i+1:0;
	tst	r4, #128	@ keys,
	beq	.L1104		@,
@ src/game/expedition.h:29:     else if(keys&KEY_DOWN) g->crew_cursor=i<11?i+1:0;
	cmp	r3, #10	@ i,
@ src/game/expedition.h:29:     else if(keys&KEY_DOWN) g->crew_cursor=i<11?i+1:0;
	addls	r2, r3, #1	@ _357, i,
@ src/game/expedition.h:29:     else if(keys&KEY_DOWN) g->crew_cursor=i<11?i+1:0;
	str	r2, [fp, #724]	@ _357, g_44(D)->crew_cursor
	b	.L1382		@
.L1097:
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _378, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _379, _378,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _380, _379,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, #12	@ _381, _380,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _381, g_44(D)->sound_event
.L1100:
	add	r3, fp, r0, lsl #2	@ _1551, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [r3, #664]	@ _383, MEM <volatile uint32_t> [(volatile struct GameState *)_1551 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #0	@ _383,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r0, r0, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2132		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r0, #4	@ i,
	bne	.L1100		@,
	b	.L1382		@
.L2088:
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	ldr	r3, [fp, #100]	@ _677, g_44(D)->bird_x
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	ldr	r2, [fp, #108]	@ _679, g_44(D)->camera_x
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	sub	r3, r3, #159	@ _678, _677,
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	cmp	r3, r2	@ _678, _679
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	ldrle	r3, [fp, #108]	@ _680, g_44(D)->camera_x
@ src/game/campaign.h:369:     if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
	suble	r3, r3, #12	@ _681, _680,
	strle	r3, [fp, #108]	@ _681, g_44(D)->camera_x
	b	.L1382		@
.L2120:
@ src/game/guide_rules.h:163:         if (reward_pin_count(g)>1) rows++;
	mov	r2, #6	@ rows,
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	ldr	r3, [fp, #368]	@ _2197, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
	b	.L1251		@
.L1068:
@ src/game/guide_rules.h:104:         if (screen==0) g->phase=g->pause_return;
	cmp	r3, #0	@ screen,
	beq	.L2133		@,
@ src/game/guide_rules.h:105:         else if (screen<=2) g->menu_screen=0;
	cmp	r3, #2	@ screen,
	bhi	.L1071		@,
	b	.L1069		@
.L1113:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	add	r3, r3, #1	@ _391, _388,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #5	@ _391,
	movcs	r3, #0	@ _391,
	b	.L1114		@
.L1115:
@ src/game/expedition.h:207:     } else if(keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
@ src/game/expedition.h:208:         if(!g->book_page && g->photo[g->album_cursor])
	ldr	r3, [fp, #736]	@ _420, g_44(D)->book_page
@ src/game/expedition.h:208:         if(!g->book_page && g->photo[g->album_cursor])
	cmp	r3, #0	@ _420,
	bne	.L1127		@,
@ src/game/expedition.h:208:         if(!g->book_page && g->photo[g->album_cursor])
	ldr	r2, [fp, #732]	@ _421, g_44(D)->album_cursor
@ src/game/expedition.h:208:         if(!g->book_page && g->photo[g->album_cursor])
	add	r2, r2, #252	@ tmp1573, _421,
	ldr	r2, [fp, r2, lsl #2]	@ _422, g_44(D)->photo[_421]
@ src/game/expedition.h:208:         if(!g->book_page && g->photo[g->album_cursor])
	cmp	r2, #0	@ _422,
	beq	.L1127		@,
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	ldr	r1, [fp, #740]	@ _423, g_44(D)->favorite
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	ldr	r2, [fp, #732]	@ _424, g_44(D)->album_cursor
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	add	r2, r2, #1	@ _425, _424,
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	cmp	r1, r2	@ _423, _425
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	ldrne	r3, [fp, #732]	@ _426, g_44(D)->album_cursor
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	addne	r3, r3, #1	@ _420, _426,
@ src/game/expedition.h:209:             g->favorite=g->favorite==g->album_cursor+1?0:g->album_cursor+1;
	str	r3, [fp, #740]	@ _420, g_44(D)->favorite
.L1127:
@ src/game/expedition.h:210:         if(g->book_page==1)g->trail_mode^=1;
	ldr	r3, [fp, #736]	@ _429, g_44(D)->book_page
@ src/game/expedition.h:210:         if(g->book_page==1)g->trail_mode^=1;
	cmp	r3, #1	@ _429,
@ src/game/expedition.h:210:         if(g->book_page==1)g->trail_mode^=1;
	ldreq	r3, [fp, #764]	@ _430, g_44(D)->trail_mode
@ src/game/expedition.h:210:         if(g->book_page==1)g->trail_mode^=1;
	eoreq	r3, r3, #1	@ _431, _430,
	streq	r3, [fp, #764]	@ _431, g_44(D)->trail_mode
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	ldr	r3, [fp, #736]	@ _432, g_44(D)->book_page
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	cmp	r3, #2	@ _432,
	bne	.L1130		@,
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	ldr	r2, [fp, #784]	@ _433, g_44(D)->reminder_map
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	ldr	r3, [fp, #820]	@ _434, g_44(D)->visit_mask
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	cmp	r2, r3	@ _433, _434
@ src/game/expedition.h:211:         if(g->book_page==2 && g->reminder_map==g->visit_mask)g->reminder=0;
	moveq	r3, #0	@ tmp1575,
	streq	r3, [fp, #780]	@ tmp1575, g_44(D)->reminder
.L1130:
@ src/game/expedition.h:212:         if(g->book_page==3 && !g->challenge_done) {
	ldr	r3, [fp, #736]	@ _435, g_44(D)->book_page
@ src/game/expedition.h:212:         if(g->book_page==3 && !g->challenge_done) {
	cmp	r3, #3	@ _435,
	bne	.L1382		@,
@ src/game/expedition.h:212:         if(g->book_page==3 && !g->challenge_done) {
	ldr	r3, [fp, #832]	@ _436, g_44(D)->challenge_done
@ src/game/expedition.h:212:         if(g->book_page==3 && !g->challenge_done) {
	cmp	r3, #0	@ _436,
	bne	.L1382		@,
@ src/game/expedition.h:213:             if(g->challenge_slot)g->challenge_slot=g->trip_hits=0;
	ldr	r2, [fp, #828]	@ _437, g_44(D)->challenge_slot
@ src/game/expedition.h:213:             if(g->challenge_slot)g->challenge_slot=g->trip_hits=0;
	cmp	r2, #0	@ _437,
	beq	.L1131		@,
@ src/game/expedition.h:213:             if(g->challenge_slot)g->challenge_slot=g->trip_hits=0;
	str	r3, [fp, #844]	@ _436, g_44(D)->trip_hits
@ src/game/expedition.h:213:             if(g->challenge_slot)g->challenge_slot=g->trip_hits=0;
	str	r3, [fp, #828]	@ _436, g_44(D)->challenge_slot
	b	.L1382		@
.L1361:
@ src/game/campaign.h:524:         if (keys & KEY_B) g->phase = OVERWORLD;
	tst	r4, #2	@ keys,
	bne	.L1359		@,
@ src/game/campaign.h:525:         else if (keys & KEY_SELECT)
	tst	r4, #4	@ keys,
	beq	.L1360		@,
@ src/game/campaign.h:526:             g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
	ldr	r3, [fp, #4]	@ _250, g_44(D)->phase
@ src/game/campaign.h:526:             g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
	cmp	r3, #3	@ _250,
@ src/game/campaign.h:526:             g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
	movne	r3, #7	@ iftmp.81_252,
@ src/game/campaign.h:526:             g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
	ldreq	r3, [fp, #208]	@ iftmp.81_252, g_44(D)->journal_return
@ src/game/campaign.h:526:             g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
	str	r3, [fp, #4]	@ iftmp.81_252, g_44(D)->phase
	b	.L1382		@
.L2107:
@ src/game/guide_rules.h:92:         if(keys&(KEY_B|KEY_R)) {g->menu_screen=screen==MENU_IMPORT?2:1;return 1;}
	cmp	r3, #9	@ screen,
	movne	r3, #1	@ iftmp.82_289,
	moveq	r3, #2	@ iftmp.82_289,
@ src/game/guide_rules.h:92:         if(keys&(KEY_B|KEY_R)) {g->menu_screen=screen==MENU_IMPORT?2:1;return 1;}
	str	r3, [fp, #392]	@ iftmp.82_289, g_44(D)->menu_screen
@ src/game/guide_rules.h:92:         if(keys&(KEY_B|KEY_R)) {g->menu_screen=screen==MENU_IMPORT?2:1;return 1;}
	b	.L1382		@
.L2058:
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #124]	@ _1019, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	cmp	r3, #11	@ _1019,
	bhi	.L1304		@,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	mov	r2, #1	@ tmp1974,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #204]	@ _1020, MEM[(const volatile struct GameState *)g_44(D)].cleared_mask
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r0, [fp, #124]	@ _1021, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ands	r3, r3, r2, lsl r0	@, tmp2594, _1020, tmp1974,
	beq	.L1304		@,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #368]	@ _1024, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r0, [fp, #124]	@ _1025, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ands	r3, r3, r2, lsl r0	@, _1027, _1024, tmp1974,
	bne	.L1304		@,
@ src/game/guide_rules.h:206:         if (keys&(KEY_B|KEY_START)) {
	ands	r2, r4, #10	@ i, keys,
	bne	.L2134		@,
@ src/game/guide_rules.h:209:         } else if (keys&KEY_A) {
	tst	r4, #1	@ keys,
	bne	.L2135		@,
@ src/game/guide_rules.h:218:         } else if ((keys&KEY_LEFT) && g->guide_step) {
	tst	r4, #32	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:218:         } else if ((keys&KEY_LEFT) && g->guide_step) {
	ldr	r3, [fp, #332]	@ _920, g_44(D)->guide_step
@ src/game/guide_rules.h:218:         } else if ((keys&KEY_LEFT) && g->guide_step) {
	cmp	r3, #0	@ _920,
	beq	.L1370		@,
@ src/game/guide_rules.h:220:             g->reply=g->branch=0;
	mov	r2, #0	@ tmp2011,
@ src/game/guide_rules.h:219:             g->guide_step--; /* replay the previous line */
	ldr	r3, [fp, #332]	@ _921, g_44(D)->guide_step
@ src/game/guide_rules.h:219:             g->guide_step--; /* replay the previous line */
	sub	r3, r3, #1	@ _922, _921,
	str	r3, [fp, #332]	@ _922, g_44(D)->guide_step
@ src/game/guide_rules.h:220:             g->reply=g->branch=0;
	str	r2, [fp, #340]	@ tmp2011, g_44(D)->branch
@ src/game/guide_rules.h:220:             g->reply=g->branch=0;
	str	r2, [fp, #336]	@ tmp2011, g_44(D)->reply
	b	.L1382		@
.L2109:
@ src/game/campaign.h:520:         g->phase = JOURNAL;
	mov	r3, #3	@ tmp2098,
@ src/game/campaign.h:519:         g->journal_return = g->phase;
	ldr	r2, [fp, #4]	@ _245, g_44(D)->phase
@ src/game/campaign.h:519:         g->journal_return = g->phase;
	str	r2, [fp, #208]	@ _245, g_44(D)->journal_return
@ src/game/campaign.h:520:         g->phase = JOURNAL;
	str	r3, [fp, #4]	@ tmp2098, g_44(D)->phase
@ src/game/campaign.h:521:         return 1;
	b	.L1382		@
.L1486:
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	mov	ip, #9	@ tmp2401,
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	mov	r1, #0	@ tmp2402,
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	mov	r2, #5	@ tmp2403,
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	ldr	r3, [fp, #20]	@ _132, g_44(D)->day
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	add	r3, r3, #1	@ _133, _132,
	str	r3, [fp, #20]	@ _133, g_44(D)->day
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	ldr	r3, [fp, #24]	@ _134, g_44(D)->time
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	add	r3, r3, #1	@ _135, _134,
	str	r3, [fp, #24]	@ _135, g_44(D)->time
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	mov	r0, fp	@, g
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	str	ip, [fp, #16]	@ tmp2401, g_44(D)->energy
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	str	r1, [fp, #56]	@ tmp2402, g_44(D)->alert
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	str	r2, [fp, #40]	@ tmp2403, g_44(D)->message
@ src/game/rules.c:460:         else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
	bl	expedition_day		@
	b	.L1382		@
.L2083:
@ src/game/campaign.h:442:     if (keys & KEY_B) { sea_finish_session(g); return 1; }
	mov	r0, fp	@, g
	bl	sea_finish_session		@
@ src/game/campaign.h:442:     if (keys & KEY_B) { sea_finish_session(g); return 1; }
	b	.L1382		@
.L2133:
@ src/game/guide_rules.h:104:         if (screen==0) g->phase=g->pause_return;
	ldr	r3, [fp, #384]	@ _298, g_44(D)->pause_return
@ src/game/guide_rules.h:104:         if (screen==0) g->phase=g->pause_return;
	str	r3, [fp, #4]	@ _298, g_44(D)->phase
	b	.L1071		@
.L2089:
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	ldr	r3, [fp, #100]	@ _683, g_44(D)->bird_x
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	ldr	r2, [fp, #108]	@ _685, g_44(D)->camera_x
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	add	r3, r3, #119	@ _684, _683,
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	cmp	r3, r2	@ _684, _685
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	ldrge	r3, [fp, #108]	@ _686, g_44(D)->camera_x
@ src/game/campaign.h:370:     if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
	addge	r3, r3, #12	@ _687, _686,
	strge	r3, [fp, #108]	@ _687, g_44(D)->camera_x
	b	.L1382		@
.L1304:
@ src/game/guide_rules.h:224:     if (g->map_book==SEA_MAP) {
	ldr	r3, [fp, #216]	@ _923, g_44(D)->map_book
@ src/game/guide_rules.h:224:     if (g->map_book==SEA_MAP) {
	cmp	r3, #12	@ _923,
@ src/game/expedition.h:23:     if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
	and	r3, r4, #2	@ n, keys,
@ src/game/guide_rules.h:224:     if (g->map_book==SEA_MAP) {
	beq	.L2136		@,
@ src/game/guide_rules.h:251:     if (keys&KEY_B) {
	cmp	r3, #0	@ n,
	beq	.L1332		@,
@ src/game/guide_rules.h:252:         if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */
	ldr	r3, [fp, #332]	@ _941, g_44(D)->guide_step
@ src/game/guide_rules.h:252:         if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */
	cmp	r3, #6	@ _941,
	beq	.L1352		@,
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	mov	r3, #0	@ tmp2022,
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	mov	r2, #7	@ tmp2025,
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	str	r3, [fp, #340]	@ tmp2022, g_44(D)->branch
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	str	r3, [fp, #336]	@ tmp2022, g_44(D)->reply
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	str	r3, [fp, #332]	@ tmp2022, g_44(D)->guide_step
@ src/game/guide_rules.h:253:         else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
	str	r2, [fp, #4]	@ tmp2025, g_44(D)->phase
	b	.L1382		@
.L2129:
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	add	r1, r1, #1	@ page, page,
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	cmp	r2, r1	@ pages, page
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	lslhi	r3, r1, #2	@ bits, page,
.L1145:
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	str	r3, [fp, #724]	@ bits, g_44(D)->crew_cursor
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	b	.L1382		@
.L1533:
@ src/game/guide_rules.h:284:         if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
	mov	r3, #4	@ bits,
	b	.L1145		@
.L1062:
@ src/game/guide_rules.h:93:         if(keys!=(screen==MENU_IMPORT?KEY_A:KEY_START))return 0;
	cmp	r4, #1	@ keys,
	bne	.L1370		@,
@ src/game/guide_rules.h:95:         g->menu_screen=screen==MENU_IMPORT?4:3;
	mov	r3, #4	@ tmp1516,
@ src/game/guide_rules.h:96:         g->save_request=((screen==MENU_IMPORT?5u:1u)<<8)|g->menu_row;
	mov	r2, #1280	@ iftmp.85_294,
@ src/game/guide_rules.h:95:         g->menu_screen=screen==MENU_IMPORT?4:3;
	str	r3, [fp, #392]	@ tmp1516, g_44(D)->menu_screen
	b	.L1066		@
.L1506:
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	ldr	r3, [fp, #40]	@ _34, g_44(D)->message
@ src/game/rules.c:524:     else if(misses<g->focus_misses || (g->phase==PLAY &&
	cmp	r3, #9	@ _34,
	beq	.L1595		@,
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	ldr	r3, [fp, #40]	@ _35, g_44(D)->message
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	cmp	r3, #3	@ _35,
	beq	.L1595		@,
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	ldr	r3, [fp, #40]	@ _36, g_44(D)->message
@ src/game/rules.c:525:           (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
	cmp	r3, #4	@ _36,
	beq	.L1595		@,
@ src/game/rules.c:526:     else if(phase==PLAY && (keys&KEY_B)) cue=FX_REST;
	ldr	r3, [sp]	@ phase, %sfp
	cmp	r3, #1	@ phase,
	beq	.L1507		@,
	b	.L1596		@
.L1359:
@ src/game/campaign.h:524:         if (keys & KEY_B) g->phase = OVERWORLD;
	mov	r3, #7	@ tmp2102,
	str	r3, [fp, #4]	@ tmp2102, g_44(D)->phase
	b	.L1382		@
.L2079:
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	mov	r0, fp	@, g
	str	r3, [sp, #12]	@ bits, %sfp
	bl	field_team		@
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	mov	r1, #24	@ tmp1597,
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	ldr	r3, [sp, #12]	@ bits, %sfp
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	str	r0, [fp, #728]	@ _473, g_44(D)->squad_draft
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	str	r1, [fp, #4]	@ tmp1597, g_44(D)->phase
@ src/game/guide_rules.h:279:         g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
	str	r3, [fp, #724]	@ bits, g_44(D)->crew_cursor
@ src/game/guide_rules.h:280:         return 1;
	b	.L1382		@
.L2053:
@ src/game/guide_rules.h:45:     g->menu_screen=source;
	mov	r3, #8	@ tmp1913,
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	mov	r2, #0	@,
	mov	r1, #11	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:45:     g->menu_screen=source;
	str	r3, [fp, #392]	@ tmp1913, g_44(D)->menu_screen
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	bl	gift_next		@
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	mov	r2, #19	@ tmp1914,
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	str	r0, [fp, #388]	@ _973, g_44(D)->menu_row
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	str	r2, [fp, #4]	@ tmp1914, g_44(D)->phase
	b	.L1382		@
.L1104:
@ src/game/expedition.h:30:     else if(keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
@ src/game/expedition.h:31:         unsigned bit=1u<<i;
	mov	r2, #1	@ tmp1563,
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ldr	r1, [fp, #420]	@ _365, g_44(D)->crew
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ands	r1, r1, r2, lsl r3	@, tmp2588, _365, tmp1563,
@ src/game/expedition.h:31:         unsigned bit=1u<<i;
	lsl	r3, r2, r3	@ bit, tmp1563, i
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	beq	.L1106		@,
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ldr	r2, [fp, #728]	@ _367, g_44(D)->squad_draft
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ands	r2, r3, r2	@ n, bit, _367
	bne	.L1107		@,
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ldr	r1, [fp, #728]	@ bits, g_44(D)->squad_draft
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	cmp	r1, #0	@ bits,
	beq	.L1107		@,
.L1108:
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	and	r0, r1, #1	@ _371, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	lsrs	r1, r1, #1	@ bits, bits,
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	add	r2, r2, r0	@ n, n, _371
@ src/game/rules.c:7:     while(bits) { n+=bits&1u; bits>>=1; }
	bne	.L1108		@,
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	cmp	r2, #3	@ n,
	bls	.L1107		@,
.L1106:
@ src/game/expedition.h:33:         else sound(g,FX_MISS);
	mov	r1, #12	@,
	mov	r0, fp	@, g
	bl	sound		@
	b	.L1382		@
.L1570:
@ src/game/rules.c:377:     if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
	mov	r1, #9	@ iftmp.154_1213,
	b	.L1471		@
.L1294:
@ src/game/guide_rules.h:192:             g->tutorial_seen=1;
	mov	r3, #1	@ tmp1964,
	str	r3, [fp, #352]	@ tmp1964, g_44(D)->tutorial_seen
@ src/game/guide_rules.h:193:             g->phase=OVERWORLD;
	mov	r3, #7	@ tmp1965,
	str	r3, [fp, #4]	@ tmp1965, g_44(D)->phase
	b	.L1382		@
.L2121:
@ src/game/guide_rules.h:166:             g->tutorial_page=0;
	mov	r3, #0	@ tmp1950,
	str	r3, [fp, #344]	@ tmp1950, g_44(D)->tutorial_page
@ src/game/guide_rules.h:167:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	ldr	r3, [fp, #352]	@ _847, g_44(D)->tutorial_seen
@ src/game/guide_rules.h:167:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	cmp	r3, #0	@ _847,
	moveq	r3, #12	@ iftmp.135_848,
	movne	r3, #7	@ iftmp.135_848,
@ src/game/guide_rules.h:167:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	str	r3, [fp, #4]	@ iftmp.135_848, g_44(D)->phase
	b	.L1382		@
.L2075:
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	mov	r2, #1	@ tmp1521,
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	str	r3, [fp, #4]	@ _297, g_44(D)->phase
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	str	r3, [fp, #392]	@ _297, g_44(D)->menu_screen
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	str	r2, [fp, #388]	@ tmp1521, g_44(D)->menu_row
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	str	r3, [fp, #400]	@ _297, g_44(D)->save_result
@ src/game/guide_rules.h:102:             g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
	b	.L1382		@
.L1456:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	str	r3, [fp, #272]	@ i, g_44(D)->badge_banner_id
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	b	.L1458		@
.L2100:
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	mov	r0, fp	@, g
	bl	rules_subject		@
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	ldr	r3, [sp, #20]	@ id, %sfp
	cmp	r3, r0	@ id, tmp2581
	bne	.L1450		@,
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	mov	r1, #1	@ tmp2356,
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	ldr	r3, [fp, #84]	@ _1319, g_44(D)->stamps
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	ldr	r2, [fp, #20]	@ _1320, g_44(D)->day
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	sub	r2, r2, #1	@ _1321, _1320,
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	orr	r3, r3, r1, lsl r2	@ _1323, _1319, tmp2356,
@ src/game/campaign.h:130:     if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
	cmp	r3, #7	@ _1323,
@ src/game/campaign.h:131:         g->badges |= 1u << 13;
	ldreq	r3, [fp, #228]	@ _1324, g_44(D)->badges
@ src/game/campaign.h:131:         g->badges |= 1u << 13;
	orreq	r3, r3, #8192	@ _1325, _1324,
	streq	r3, [fp, #228]	@ _1325, g_44(D)->badges
.L1450:
@ src/game/campaign.h:132:     if (centered && g->airborne) g->badges |= 1u << 14;
	ldr	r3, [fp, #92]	@ _1326, g_44(D)->airborne
@ src/game/campaign.h:132:     if (centered && g->airborne) g->badges |= 1u << 14;
	cmp	r3, #0	@ _1326,
@ src/game/campaign.h:132:     if (centered && g->airborne) g->badges |= 1u << 14;
	ldrne	r3, [fp, #228]	@ _1327, g_44(D)->badges
@ src/game/campaign.h:132:     if (centered && g->airborne) g->badges |= 1u << 14;
	orrne	r3, r3, #16384	@ _1328, _1327,
	strne	r3, [fp, #228]	@ _1328, g_44(D)->badges
	b	.L1449		@
.L2102:
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	ldr	r1, [fp, #72]	@ _1188, g_44(D)->focus_misses
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	cmp	r1, #0	@ _1188,
	bne	.L1464		@,
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	ldr	r1, [fp, #64]	@ _1189, g_44(D)->focus_pos
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	cmp	r1, r3	@ _1189, _1458
	bcc	.L1464		@,
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	ldr	r0, [fp, #64]	@ _1190, g_44(D)->focus_pos
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	add	r1, r3, #2	@ _1191, _1458,
@ src/game/rules.c:369:     if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
	cmp	r0, r1	@ _1190, _1191
	bcs	.L1464		@,
@ src/game/rules.c:371:         g->message=MSG_STAMP;
	mov	ip, #13	@ tmp2376,
@ src/game/rules.c:370:         g->stamps|=1u<<(g->day-1);
	ldr	r0, [fp, #20]	@ _1192, g_44(D)->day
@ src/game/rules.c:370:         g->stamps|=1u<<(g->day-1);
	ldr	r1, [fp, #84]	@ _1195, g_44(D)->stamps
@ src/game/rules.c:370:         g->stamps|=1u<<(g->day-1);
	sub	r0, r0, #1	@ _1193, _1192,
@ src/game/rules.c:370:         g->stamps|=1u<<(g->day-1);
	orr	r1, r1, r2, lsl r0	@ _1196, _1195, tmp2369,
	str	r1, [fp, #84]	@ _1196, g_44(D)->stamps
@ src/game/rules.c:371:         g->message=MSG_STAMP;
	str	ip, [fp, #40]	@ tmp2376, g_44(D)->message
@ src/game/rules.c:372:         if(g->region==9)g->flight_guard=1; /* birch trail shelter */
	ldr	r1, [fp, #124]	@ _1197, g_44(D)->region
@ src/game/rules.c:372:         if(g->region==9)g->flight_guard=1; /* birch trail shelter */
	cmp	r1, #9	@ _1197,
@ src/game/rules.c:372:         if(g->region==9)g->flight_guard=1; /* birch trail shelter */
	streq	r2, [fp, #252]	@ tmp2369, g_44(D)->flight_guard
@ src/game/rules.c:373:         if(g->region==10)g->score+=4;     /* mirrored lake bonus */
	ldr	r2, [fp, #124]	@ _1198, g_44(D)->region
@ src/game/rules.c:373:         if(g->region==10)g->score+=4;     /* mirrored lake bonus */
	cmp	r2, #10	@ _1198,
@ src/game/rules.c:373:         if(g->region==10)g->score+=4;     /* mirrored lake bonus */
	ldreq	r2, [fp, #28]	@ _1199, g_44(D)->score
@ src/game/rules.c:373:         if(g->region==10)g->score+=4;     /* mirrored lake bonus */
	addeq	r2, r2, #4	@ _1200, _1199,
	streq	r2, [fp, #28]	@ _1200, g_44(D)->score
	b	.L1464		@
.L2096:
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	r2, [fp, #124]	@ _1413, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	ip, [fp, #8]	@ _1414, MEM[(const volatile struct GameState *)g_44(D)].habitat
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	lr, [sp, #16]	@ tmp2520, %sfp
	add	ip, ip, ip, lsl #1	@ tmp2223, _1414, _1414,
	add	r2, r2, r2, lsl #3	@ tmp2220, _1413, _1413,
	add	r2, r2, ip	@ tmp2224, tmp2220, tmp2223
@ src/game/field_activity.h:21:     unsigned id=region_species(g->region,g->habitat*3+g->selection);
	ldr	ip, [fp, #12]	@ _1416, MEM[(const volatile struct GameState *)g_44(D)].selection
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, lr, r2	@ tmp2225, tmp2520, tmp2224
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	mov	r0, #24	@ tmp2233,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r2, r2, ip	@ tmp2226, tmp2225, _1416
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	mov	ip, lr	@ tmp2234, tmp2520
@ src/game/species_data.h:64:     return visits[region][slot];
	ldrb	r2, [r2, #1336]	@ zero_extendqisi2	@ _1419, visits[_1413][_1417]
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	mla	ip, r0, r2, ip	@ tmp2234, tmp2233, _1419, tmp2234
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	ldr	r0, [ip, #420]	@ birds[_1419].preferred, birds[_1419].preferred
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	ldr	ip, [fp, #24]	@ _1422, MEM[(const volatile struct GameState *)g_44(D)].time
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	cmp	ip, r0	@ _1422, birds[_1419].preferred
@ src/game/field_activity.h:22:     unsigned action=activity[id];
	add	r0, lr, r2	@ tmp2230, tmp2520, _1419
@ src/game/field_activity.h:22:     unsigned action=activity[id];
	ldrb	ip, [r0, #1836]	@ zero_extendqisi2	@ action, activity[_1419]
	str	ip, [sp, #24]	@ action, %sfp
@ src/game/field_activity.h:23:     if(g->time==birds[id].preferred) return action;
	beq	.L1400		@,
@ src/game/field_activity.h:24:     if(g->time==1 && action!=FIELD_FORAGE) return FIELD_REST;
	ldr	r0, [fp, #24]	@ _1424, MEM[(const volatile struct GameState *)g_44(D)].time
@ src/game/field_activity.h:24:     if(g->time==1 && action!=FIELD_FORAGE) return FIELD_REST;
	sub	lr, r0, #1	@, tmp2243,
	rsbs	r0, lr, #0	@ tmp2243,,
	adc	r0, r0, lr	@ tmp2243, tmp2243,
	cmp	ip, #0	@ action,
	moveq	r0, #0	@ tmp2243,
	cmp	r0, #0	@ tmp2243,
	bne	.L1557		@,
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	ldr	ip, [fp, #8]	@ _1425, MEM[(const volatile struct GameState *)g_44(D)].habitat
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	cmp	ip, #1	@ _1425,
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	streq	r0, [sp, #24]	@ tmp2243, %sfp
@ src/game/field_activity.h:25:     if(g->habitat==1) return FIELD_FORAGE;
	beq	.L1400		@,
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	ldr	r0, [fp, #24]	@ _1426, MEM[(const volatile struct GameState *)g_44(D)].time
@ src/game/field_activity.h:26:     return ((id+g->time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
	add	r2, r2, r0	@ _1427, _1419, _1426
@ src/game/expedition.h:141:     unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
	ands	r2, r2, #1	@ action, _1427,
	movne	r2, #3	@ action,
	str	r2, [sp, #24]	@ action, %sfp
	b	.L1400		@
.L2095:
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	ldr	r2, [fp, #56]	@ _1169, g_44(D)->alert
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	cmp	r2, #1	@ _1169,
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	ldrls	r2, [fp, #56]	@ _1170, g_44(D)->alert
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	addls	r2, r2, #1	@ iftmp.152_1172, _1170,
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
@ src/game/rules.c:359:     g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
	movhi	r2, #2	@ iftmp.152_1172,
	b	.L1399		@
.L1116:
@ src/game/expedition.h:200:         } else if(g->book_page==3) {
	ldr	r3, [fp, #736]	@ _404, g_44(D)->book_page
@ src/game/expedition.h:200:         } else if(g->book_page==3) {
	cmp	r3, #3	@ _404,
	beq	.L2137		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r2, #0	@ _394,
@ src/game/expedition.h:206:         } else g->visit_mask=book_next(g->visit_mask,REGION_COUNT,left);
	ldr	r3, [fp, #820]	@ _415, g_44(D)->visit_mask
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	beq	.L1125		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #0	@ _415,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	subne	r3, r3, #1	@ _417, _415,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	moveq	r3, #11	@ _417,
.L1126:
@ src/game/expedition.h:206:         } else g->visit_mask=book_next(g->visit_mask,REGION_COUNT,left);
	str	r3, [fp, #820]	@ _417, g_44(D)->visit_mask
	b	.L1382		@
.L2090:
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	ldr	r3, [fp, #104]	@ _689, g_44(D)->bird_y
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	ldr	r2, [fp, #112]	@ _691, g_44(D)->camera_y
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	sub	r3, r3, #39	@ _690, _689,
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	cmp	r3, r2	@ _690, _691
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	ldrle	r3, [fp, #112]	@ _692, g_44(D)->camera_y
@ src/game/campaign.h:371:     if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
	suble	r3, r3, #8	@ _693, _692,
	strle	r3, [fp, #112]	@ _693, g_44(D)->camera_y
	b	.L1382		@
.L1146:
@ src/game/guide_rules.h:285:         if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
	sub	r2, r2, #1	@ iftmp.97_484, pages,
	b	.L1148		@
.L2113:
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	ldr	r3, [fp, #388]	@ _300, g_44(D)->menu_row
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	cmp	r3, #0	@ _300,
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	ldrne	r2, [fp, #388]	@ _301, g_44(D)->menu_row
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	sub	r2, r2, #1	@ iftmp.87_305, iftmp.86_303,
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	str	r2, [fp, #388]	@ iftmp.87_305, g_44(D)->menu_row
@ src/game/guide_rules.h:111:     if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
	b	.L1382		@
.L2094:
@ src/game/rules.c:443:                 g->focus_stage=1;
	mov	r3, #1	@ tmp2171,
@ src/game/rules.c:444:                 g->follow_left=campaign_follow_time(g);
	mov	r0, fp	@, g
@ src/game/rules.c:443:                 g->focus_stage=1;
	str	r3, [fp, #76]	@ tmp2171, g_44(D)->focus_stage
@ src/game/rules.c:444:                 g->follow_left=campaign_follow_time(g);
	bl	campaign_follow_time		@
@ src/game/rules.c:445:                 g->message=MSG_TRACK;
	mov	r2, #11	@ tmp2172,
@ src/game/rules.c:444:                 g->follow_left=campaign_follow_time(g);
	str	r0, [fp, #80]	@ _106, g_44(D)->follow_left
@ src/game/rules.c:445:                 g->message=MSG_TRACK;
	str	r2, [fp, #40]	@ tmp2172, g_44(D)->message
	b	.L1382		@
.L1222:
@ src/game/campaign.h:170:     if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
	mov	r3, #12	@ tmp1846,
	str	r3, [fp, #236]	@ tmp1846,
@ src/game/campaign.h:170:     if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
	ldr	r3, [fp, #424]	@ _780,
@ src/game/campaign.h:170:     if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
	str	r3, [fp, #428]	@ _780,
	b	.L1214		@
.L2060:
@ src/game/campaign.h:536:         if (keys & KEY_B) g->phase = OVERWORLD;
	ands	r2, r4, #2	@ _268, keys,
@ src/game/campaign.h:536:         if (keys & KEY_B) g->phase = OVERWORLD;
	movne	r3, #7	@ tmp2106,
	strne	r3, [fp, #4]	@ tmp2106, g_44(D)->phase
@ src/game/campaign.h:536:         if (keys & KEY_B) g->phase = OVERWORLD;
	bne	.L1382		@,
@ src/game/campaign.h:537:         else if (keys & KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1373		@,
@ src/game/campaign.h:538:             if (g->route_cursor == REGION_COUNT) { open_gifts(g,GIFTS_FROM_ROUTES); return 1; } /* keepsakes */
	ldr	r3, [fp, #220]	@ _270, g_44(D)->route_cursor
@ src/game/campaign.h:538:             if (g->route_cursor == REGION_COUNT) { open_gifts(g,GIFTS_FROM_ROUTES); return 1; } /* keepsakes */
	cmp	r3, #12	@ _270,
	beq	.L2138		@,
@ src/game/campaign.h:539:             if (g->route_cursor > g->unlocked && !g->assist) return 0;
	ldr	r2, [fp, #220]	@ _271, g_44(D)->route_cursor
@ src/game/campaign.h:539:             if (g->route_cursor > g->unlocked && !g->assist) return 0;
	ldr	r3, [fp, #128]	@ _272, g_44(D)->unlocked
@ src/game/campaign.h:539:             if (g->route_cursor > g->unlocked && !g->assist) return 0;
	cmp	r2, r3	@ _271, _272
	bls	.L1375		@,
@ src/game/campaign.h:539:             if (g->route_cursor > g->unlocked && !g->assist) return 0;
	ldr	r3, [fp, #240]	@ _273, g_44(D)->assist
@ src/game/campaign.h:539:             if (g->route_cursor > g->unlocked && !g->assist) return 0;
	cmp	r3, #0	@ _273,
	beq	.L1370		@,
.L1375:
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	mov	lr, #14	@ tmp2112,
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	mov	r2, #0	@ tmp2122,
@ src/game/campaign.h:9:     g->facing = 2;
	mov	r0, #2	@ tmp2121,
@ src/game/campaign.h:541:             g->phase = OVERWORLD;
	mov	r1, #7	@ tmp2128,
@ src/game/campaign.h:540:             map_arrival(g,g->route_cursor);
	ldr	ip, [fp, #220]	@ _274, g_44(D)->route_cursor
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	r3, .L2155	@ tmp2110,
	mla	r3, lr, ip, r3	@ tmp2113, tmp2112, _274, tmp2113
@ src/game/campaign.h:5:     g->region = map;
	str	ip, [fp, #124]	@ _274, g_44(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	ip, [fp, #216]	@ _274, g_44(D)->map_book
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldrb	ip, [r3, #146]	@ zero_extendqisi2	@ _1126, province_map[_274].guide_x
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldrb	lr, [r3, #147]	@ zero_extendqisi2	@ _1129, province_map[_274].guide_y
@ src/game/campaign_rules_data.h:55: unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
	sub	r3, ip, #1	@ _1127, _1126,
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r3, [fp, #132]	@ _1127, g_44(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	lr, [fp, #136]	@ _1129, g_44(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r0, [fp, #140]	@ tmp2121, g_44(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r2, [fp, #296]	@ tmp2122, g_44(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r2, [fp, #288]	@ tmp2122, g_44(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r2, [fp, #284]	@ tmp2122, g_44(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r2, [fp, #304]	@ tmp2122, g_44(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r2, [fp, #292]	@ tmp2122, g_44(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r2, [fp, #300]	@ tmp2122, g_44(D)->notice
@ src/game/campaign.h:541:             g->phase = OVERWORLD;
	str	r1, [fp, #4]	@ tmp2128, g_44(D)->phase
	b	.L1382		@
.L2122:
@ src/game/guide_rules.h:169:             g->tutorial_page=0;
	str	r3, [fp, #344]	@ _846, g_44(D)->tutorial_page
@ src/game/guide_rules.h:170:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	ldr	r3, [fp, #352]	@ _850, g_44(D)->tutorial_seen
@ src/game/guide_rules.h:170:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	cmp	r3, #0	@ _850,
	moveq	r3, #12	@ iftmp.136_851,
	movne	r3, #7	@ iftmp.136_851,
@ src/game/guide_rules.h:170:             g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
	str	r3, [fp, #4]	@ iftmp.136_851, g_44(D)->phase
	b	.L1382		@
.L2108:
@ src/game/guide_rules.h:58:             sea_board(g);
	mov	r0, fp	@, g
@ src/game/guide_rules.h:57:             g->reward_return=0;
	str	r3, [fp, #644]	@ tmp1823, g_44(D)->reward_return
@ src/game/guide_rules.h:58:             sea_board(g);
	bl	sea_board		@
@ src/game/guide_rules.h:59:             return 1;
	b	.L1382		@
.L2114:
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	ldr	r3, [fp, #388]	@ _307, g_44(D)->menu_row
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	add	r3, r3, #1	@ _308, _307,
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	cmp	r2, r3	@ iftmp.86_303, _308
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	ldrne	r1, [fp, #388]	@ _309, g_44(D)->menu_row
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	addne	r1, r1, #1	@ _299, _309,
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	str	r1, [fp, #388]	@ _299, g_44(D)->menu_row
@ src/game/guide_rules.h:112:     if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
	b	.L1382		@
.L2119:
@ src/game/guide_rules.h:159:             g->menu_screen=0;g->menu_row=3;g->phase=PAUSE;
	mov	r3, #0	@ tmp1924,
	str	r3, [fp, #392]	@ tmp1924, g_44(D)->menu_screen
@ src/game/guide_rules.h:159:             g->menu_screen=0;g->menu_row=3;g->phase=PAUSE;
	mov	r3, #3	@ tmp1925,
	str	r3, [fp, #388]	@ tmp1925, g_44(D)->menu_row
@ src/game/guide_rules.h:159:             g->menu_screen=0;g->menu_row=3;g->phase=PAUSE;
	mov	r3, #13	@ tmp1926,
	str	r3, [fp, #4]	@ tmp1926, g_44(D)->phase
	b	.L1382		@
.L1224:
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	cmp	r3, #11	@ step,
	bhi	.L1225		@,
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	ldr	r0, .L2155	@ tmp2520,
	str	r0, [sp, #16]	@ tmp2520, %sfp
	add	r0, r0, r3	@ tmp1850, tmp2520, step
	ldrb	r0, [r0, #1892]	@ zero_extendqisi2	@ _799, sequence[step_775]
@ src/game/campaign.h:172:     if (step < sizeof(sequence) && (keys & sequence[step])) {
	tst	r0, r4	@ _799, keys
	beq	.L1226		@,
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	ldr	r0, [fp, #424]	@ _787, g_44(D)->game_ticks
@ src/game/campaign.h:176:         if (++step == sizeof(sequence)) {
	cmp	r3, #11	@ step,
@ src/game/campaign.h:175:         g->cheat_ticks=g->game_ticks;
	str	r0, [fp, #428]	@ _787, g_44(D)->cheat_ticks
@ src/game/campaign.h:176:         if (++step == sizeof(sequence)) {
	add	r3, r3, #1	@ step, step,
	beq	.L2139		@,
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	cmp	r3, #8	@ step,
@ src/game/campaign.h:186:         g->cheat_step = step;
	str	r3, [fp, #236]	@ step, g_44(D)->cheat_step
@ src/game/campaign.h:513:     if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
	bhi	.L1382		@,
	b	.L1214		@
.L1226:
@ src/game/campaign.h:189:     g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
	tst	r4, #64	@ keys,
	beq	.L1216		@,
@ src/game/campaign.h:189:     g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
	cmp	r3, #2	@ step,
	beq	.L2036		@,
	b	.L2034		@
.L2139:
@ src/game/campaign.h:177:             g->cheat_step = 0;
	mov	r3, #0	@ tmp1853,
	str	r3, [fp, #236]	@ tmp1853, g_44(D)->cheat_step
@ src/game/campaign.h:178:             g->assist ^= 1;
	ldr	r2, [fp, #240]	@ _789, g_44(D)->assist
@ src/game/campaign.h:178:             g->assist ^= 1;
	eor	r2, r2, #1	@ _790, _789,
	str	r2, [fp, #240]	@ _790, g_44(D)->assist
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r2, [fp, #360]	@ _801, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r2, r2, #256	@ _802, _801,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r2, r2, #255	@ _803, _802,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r2, r2, #15	@ _804, _803,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r2, [fp, #360]	@ _804, g_44(D)->sound_event
.L1230:
	add	r2, fp, r3, lsl #2	@ _2311, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r2, #664]	@ _806, MEM <volatile uint32_t> [(volatile struct GameState *)_2311 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _806,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r3, r3, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2140		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r3, #4	@ i,
	bne	.L1230		@,
.L1229:
@ src/game/campaign.h:180:             if (!g->assist && g->map_book > g->unlocked) {
	ldr	r3, [fp, #240]	@ _791, g_44(D)->assist
@ src/game/campaign.h:180:             if (!g->assist && g->map_book > g->unlocked) {
	cmp	r3, #0	@ _791,
	bne	.L1382		@,
@ src/game/campaign.h:180:             if (!g->assist && g->map_book > g->unlocked) {
	ldr	r1, [fp, #216]	@ _792, g_44(D)->map_book
@ src/game/campaign.h:180:             if (!g->assist && g->map_book > g->unlocked) {
	ldr	r2, [fp, #128]	@ _793, g_44(D)->unlocked
@ src/game/campaign.h:180:             if (!g->assist && g->map_book > g->unlocked) {
	cmp	r1, r2	@ _792, _793
	bls	.L1382		@,
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	mov	r1, #14	@ tmp1859,
@ src/game/campaign.h:9:     g->facing = 2;
	mov	r0, #2	@ tmp1868,
@ src/game/campaign.h:181:                 map_arrival(g, g->unlocked);
	ldr	r2, [fp, #128]	@ _794, g_44(D)->unlocked
@ src/game/campaign_rules_data.h:51: unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
	ldr	ip, [sp, #16]	@ tmp1860, %sfp
	mla	ip, r1, r2, ip	@ tmp1860, tmp1859, _794, tmp1860
	ldrb	r1, [ip, #146]	@ zero_extendqisi2	@ _810, province_map[_794].guide_x
@ src/game/campaign_rules_data.h:52: unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
	ldrb	ip, [ip, #147]	@ zero_extendqisi2	@ _813, province_map[_794].guide_y
@ src/game/campaign.h:5:     g->region = map;
	str	r2, [fp, #124]	@ _794, g_44(D)->region
@ src/game/campaign.h:6:     g->map_book = map;
	str	r2, [fp, #216]	@ _794, g_44(D)->map_book
@ src/game/campaign_rules_data.h:55: unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
	sub	r2, r1, #1	@ _811, _810,
@ src/game/campaign.h:7:     g->map_x = world_spawn_x(map);
	str	r2, [fp, #132]	@ _811, g_44(D)->map_x
@ src/game/campaign.h:8:     g->map_y = world_spawn_y(map);
	str	ip, [fp, #136]	@ _813, g_44(D)->map_y
@ src/game/campaign.h:9:     g->facing = 2;
	str	r0, [fp, #140]	@ tmp1868, g_44(D)->facing
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #296]	@ _791, g_44(D)->encounter
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #288]	@ _791, g_44(D)->flush_ticks
@ src/game/campaign.h:10:     g->world_ticks = g->flush_ticks = g->encounter = 0;
	str	r3, [fp, #284]	@ _791, g_44(D)->world_ticks
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #304]	@ _791, g_44(D)->start_habitat
@ src/game/campaign.h:11:     g->wild_slot = g->start_habitat = 0;
	str	r3, [fp, #292]	@ _791, g_44(D)->wild_slot
@ src/game/campaign.h:12:     g->notice = MAP_NOTICE_NONE;
	str	r3, [fp, #300]	@ _791, g_44(D)->notice
@ src/game/campaign.h:182:                 if(g->phase==PLAY) start_trip(g);
	ldr	r3, [fp, #4]	@ _795, g_44(D)->phase
@ src/game/campaign.h:182:                 if(g->phase==PLAY) start_trip(g);
	cmp	r3, #1	@ _795,
	bne	.L1382		@,
.L1379:
@ src/game/campaign.h:182:                 if(g->phase==PLAY) start_trip(g);
	mov	r0, fp	@, g
	bl	start_trip		@
	b	.L1382		@
.L2091:
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	ldr	r3, [fp, #104]	@ _695, g_44(D)->bird_y
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	ldr	r2, [fp, #112]	@ _697, g_44(D)->camera_y
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	add	r3, r3, #41	@ _696, _695,
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	cmp	r3, r2	@ _696, _697
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	ldrge	r3, [fp, #112]	@ _698, g_44(D)->camera_y
@ src/game/campaign.h:372:     if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
	addge	r3, r3, #8	@ _699, _698,
	strge	r3, [fp, #112]	@ _699, g_44(D)->camera_y
	b	.L1382		@
.L2097:
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	ldr	r2, [fp, #784]	@ _1354, g_44(D)->reminder_map
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	ldr	r3, [fp, #124]	@ _1355, g_44(D)->region
@ src/game/expedition.h:146:     if(g->reminder==slot+1 && g->reminder_map==g->region) {
	cmp	r2, r3	@ _1354, _1355
	bne	.L1404		@,
@ src/game/expedition.h:147:         g->friends[g->region]|=4;g->reminder=0;
	mov	r1, #0	@ tmp2250,
@ src/game/expedition.h:147:         g->friends[g->region]|=4;g->reminder=0;
	ldr	r3, [fp, #124]	@ _1356, g_44(D)->region
	add	r3, fp, r3, lsl #2	@ _2171, g, _1356,
@ src/game/expedition.h:147:         g->friends[g->region]|=4;g->reminder=0;
	ldr	r2, [r3, #1320]	@ _1357, MEM <volatile uint32_t> [(volatile struct GameState *)_2171 + 1320B]
@ src/game/expedition.h:147:         g->friends[g->region]|=4;g->reminder=0;
	orr	r2, r2, #4	@ _1358, _1357,
	str	r2, [r3, #1320]	@ _1358, MEM <volatile uint32_t> [(volatile struct GameState *)_2171 + 1320B]
@ src/game/expedition.h:147:         g->friends[g->region]|=4;g->reminder=0;
	str	r1, [fp, #780]	@ tmp2250, g_44(D)->reminder
	b	.L1404		@
.L2131:
@ src/game/guide_rules.h:191:         if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
	tst	r4, #17	@ keys,
	bne	.L1294		@,
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	tst	r4, #2	@ keys,
	beq	.L1298		@,
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	ldr	r3, [fp, #344]	@ _61, g_44(D)->tutorial_page
@ src/game/guide_rules.h:194:         } else if ((keys&KEY_B) && !g->tutorial_page) {
	cmp	r3, #0	@ _61,
	bne	.L1302		@,
.L1515:
@ src/game/guide_rules.h:196:             g->tutorial_seen=1;
	mov	r3, #1	@ tmp1968,
	str	r3, [fp, #352]	@ tmp1968, g_44(D)->tutorial_seen
@ src/game/guide_rules.h:197:             g->phase=OVERWORLD;
	mov	r3, #7	@ tmp1969,
	str	r3, [fp, #4]	@ tmp1969, g_44(D)->phase
	b	.L1382		@
.L1298:
@ src/game/guide_rules.h:199:         else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
	tst	r4, #34	@ keys,
	beq	.L1370		@,
	b	.L1302		@
.L1299:
@ src/game/guide_rules.h:198:         } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
	tst	r4, #17	@ keys,
	beq	.L1298		@,
.L1301:
@ src/game/guide_rules.h:198:         } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
	ldr	r3, [fp, #344]	@ _902, g_44(D)->tutorial_page
@ src/game/guide_rules.h:198:         } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
	add	r3, r3, #1	@ _903, _902,
	str	r3, [fp, #344]	@ _903, g_44(D)->tutorial_page
	b	.L1382		@
.L1125:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	add	r3, r3, #1	@ _417, _415,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #12	@ _417,
	movcs	r3, #0	@ _417,
	b	.L1126		@
.L2132:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _384, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _384, MEM <volatile uint32_t> [(volatile struct GameState *)_1551 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1382		@
.L2123:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	tst	r4, #64	@ keys,
@ src/game/guide_rules.h:172:             g->wardrobe_row=wardrobe_turn(g->wardrobe_row,rows,keys&KEY_UP);
	ldr	r3, [fp, #308]	@ _853, g_44(D)->wardrobe_row
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	bne	.L2141		@,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	add	r3, r3, #1	@ _858, _853,
@ src/game/guide_rules.h:41:     return old+1==count ? 0 : old+1;
	cmp	r2, r3	@ rows, _858
	moveq	r3, #0	@ _858,
.L1265:
@ src/game/guide_rules.h:172:             g->wardrobe_row=wardrobe_turn(g->wardrobe_row,rows,keys&KEY_UP);
	str	r3, [fp, #308]	@ _858, g_44(D)->wardrobe_row
	b	.L1382		@
.L2099:
@ src/game/campaign.h:103:     if (slot == boss && centered && (map != 11 || g->airborne)) {
	ldr	r3, [fp, #92]	@ _1268, g_44(D)->airborne
@ src/game/campaign.h:103:     if (slot == boss && centered && (map != 11 || g->airborne)) {
	cmp	r3, #0	@ _1268,
	moveq	lr, #2	@ _1763,
	beq	.L1429		@,
	b	.L1434		@
.L1107:
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	ldr	r2, [fp, #728]	@ _375, g_44(D)->squad_draft
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	eor	r3, r3, r2	@ _376, bit, _375
	str	r3, [fp, #728]	@ _376, g_44(D)->squad_draft
@ src/game/expedition.h:32:         if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
	b	.L1382		@
.L2080:
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r3, #0	@ tmp1887,
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r0, #7	@ tmp1889,
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r1, #1024	@ tmp1890,
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	mov	r2, #13	@ tmp1891,
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r3, [fp, #384]	@ tmp1887, g_44(D)->pause_return
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r3, [fp, #388]	@ tmp1887, g_44(D)->menu_row
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r0, [fp, #392]	@ tmp1889, g_44(D)->menu_screen
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r1, [fp, #396]	@ tmp1890, g_44(D)->save_request
@ src/game/campaign.h:404:             g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
	str	r2, [fp, #4]	@ tmp1891, g_44(D)->phase
	b	.L1382		@
.L2134:
@ src/game/guide_rules.h:207:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #340]	@ _1027, g_44(D)->branch
@ src/game/guide_rules.h:207:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #336]	@ _1027, g_44(D)->reply
@ src/game/guide_rules.h:207:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #332]	@ _1027, g_44(D)->guide_step
@ src/game/guide_rules.h:208:             g->phase=OVERWORLD;
	mov	r3, #7	@ tmp1982,
	str	r3, [fp, #4]	@ tmp1982, g_44(D)->phase
	b	.L1382		@
.L2059:
@ src/game/campaign.h:534:     if (g->phase == OVERWORLD) return map_input(g, keys);
	mov	r1, r4	@, keys
	mov	r0, fp	@, g
	bl	map_input		@
@ src/game/rules.c:506:     if(!handle_input(g,keys)) return 0;
	cmp	r0, #0	@ tmp2570,
	bne	.L1382		@,
	b	.L1370		@
.L2101:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _1452, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _1452, MEM <volatile uint32_t> [(volatile struct GameState *)_1106 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1461		@
.L2130:
@ src/game/rules.c:465:             g->flock_ticks=0;
	mov	r1, #0	@ tmp2408,
@ src/game/rules.c:466:             g->message=MSG_FLOCK;
	mov	r2, #15	@ tmp2409,
@ src/game/rules.c:464:             g->score+=3;
	ldr	r3, [fp, #28]	@ _142, g_44(D)->score
@ src/game/rules.c:464:             g->score+=3;
	add	r3, r3, #3	@ _143, _142,
	str	r3, [fp, #28]	@ _143, g_44(D)->score
@ src/game/rules.c:467:             sound(g,FX_WINGS);
	mov	r0, fp	@, g
@ src/game/rules.c:465:             g->flock_ticks=0;
	str	r1, [fp, #280]	@ tmp2408, g_44(D)->flock_ticks
@ src/game/rules.c:467:             sound(g,FX_WINGS);
	mov	r1, #5	@,
@ src/game/rules.c:466:             g->message=MSG_FLOCK;
	str	r2, [fp, #40]	@ tmp2409, g_44(D)->message
@ src/game/rules.c:467:             sound(g,FX_WINGS);
	bl	sound		@
	b	.L1382		@
.L2085:
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	ldr	r1, [fp, #468]	@ _1088, g_44(D)->sea_route
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	ldr	r3, [fp, #28]	@ _1080, g_44(D)->score
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	add	r3, r3, #2	@ _2280, _1080,
	cmp	r1, #0	@ _1088,
	addeq	r3, r3, #1	@,, _972, _2280
@ src/game/rules.c:186:     sound(g,first?FX_GOLD:FX_SHUTTER);
	mov	r0, #9	@ iftmp.121_645,
@ src/game/rules.c:185:     g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
	str	r3, [fp, #28]	@ _972, g_44(D)->score
	b	.L1512		@
.L1373:
@ src/game/campaign.h:542:         } else if (keys & page_keys) g->route_cursor = page_after(g->route_cursor,keys,REGION_COUNT+1);
	tst	r4, #240	@ keys,
	beq	.L1370		@,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	tst	r4, #96	@ keys,
@ src/game/campaign.h:542:         } else if (keys & page_keys) g->route_cursor = page_after(g->route_cursor,keys,REGION_COUNT+1);
	ldr	r3, [fp, #220]	@ _276, g_44(D)->route_cursor
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	bne	.L2142		@,
@ src/game/campaign.h:200:     return index+1 == count ? 0 : index+1;
	cmp	r3, #12	@ _276,
	addne	r3, r3, #1	@, _279, _276,
	moveq	r3, #0	@, _279,
.L1377:
@ src/game/campaign.h:542:         } else if (keys & page_keys) g->route_cursor = page_after(g->route_cursor,keys,REGION_COUNT+1);
	str	r3, [fp, #220]	@ _279, g_44(D)->route_cursor
	b	.L1382		@
.L1428:
@ src/game/campaign.h:63:     g->energy += amount;
	ldr	r3, [fp, #16]	@ _1250, g_44(D)->energy
@ src/game/campaign.h:63:     g->energy += amount;
	add	r3, r3, #1	@ _1251, _1250,
	str	r3, [fp, #16]	@ _1251, g_44(D)->energy
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	ldr	r3, [fp, #16]	@ _1252, g_44(D)->energy
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	cmp	r3, #9	@ _1252,
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	movhi	r3, #9	@ tmp2303,
	strhi	r3, [fp, #16]	@ tmp2303, g_44(D)->energy
	b	.L1420		@
.L2081:
@ src/game/campaign.h:409:             g->assist = 1;
	mov	r3, #1	@ tmp1892,
	str	r3, [fp, #240]	@ tmp1892, g_44(D)->assist
@ src/game/campaign.h:411:             g->phase = ROUTES;
	mov	r3, #10	@ tmp1893,
@ src/game/campaign.h:410:             g->route_cursor = g->map_book;
	ldr	r2, [fp, #216]	@ _827, g_44(D)->map_book
@ src/game/campaign.h:410:             g->route_cursor = g->map_book;
	str	r2, [fp, #220]	@ _827, g_44(D)->route_cursor
@ src/game/campaign.h:411:             g->phase = ROUTES;
	str	r3, [fp, #4]	@ tmp1893, g_44(D)->phase
	b	.L1382		@
.L2110:
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	cmp	r3, #0	@ _456,
@ src/game/campaign.h:529:                 g->atlas_page = page_after(g->atlas_page,keys,(SPECIES_COUNT+5)/6);
	ldr	r3, [fp, #148]	@ _255, g_44(D)->atlas_page
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	bne	.L2143		@,
@ src/game/campaign.h:200:     return index+1 == count ? 0 : index+1;
	cmp	r3, #6	@ _255,
	addne	r3, r3, #1	@, _258, _255,
	moveq	r3, #0	@, _258,
.L1366:
@ src/game/campaign.h:529:                 g->atlas_page = page_after(g->atlas_page,keys,(SPECIES_COUNT+5)/6);
	str	r3, [fp, #148]	@ _258, g_44(D)->atlas_page
	b	.L1382		@
.L1078:
@ src/game/guide_rules.h:125:         } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
	cmp	r3, #1	@ screen,
	beq	.L2144		@,
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	ldr	r3, [fp, #388]	@ _331, g_44(D)->menu_row
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	add	r3, r3, #100	@ tmp1543, _331,
	add	r3, fp, r3, lsl #2	@ tmp1544, g, tmp1543,
	ldr	r3, [r3, #4]	@ _332, g_44(D)->save_slots[_331]
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	cmp	r3, #1	@ _332,
	beq	.L1089		@,
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	ldr	r3, [fp, #388]	@ _333, g_44(D)->menu_row
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	add	r3, r3, #100	@ tmp1546, _333,
	add	r3, fp, r3, lsl #2	@ tmp1547, g, tmp1546,
	ldr	r3, [r3, #4]	@ _334, g_44(D)->save_slots[_333]
@ src/game/guide_rules.h:128:         } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
	cmp	r3, #2	@ _334,
	beq	.L1089		@,
@ src/game/guide_rules.h:131:         else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
	mov	r3, #4	@ tmp1551,
	str	r3, [fp, #392]	@ tmp1551, g_44(D)->menu_screen
@ src/game/guide_rules.h:131:         else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
	ldr	r3, [fp, #388]	@ _337, g_44(D)->menu_row
@ src/game/guide_rules.h:131:         else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
	orr	r3, r3, #512	@ _338, _337,
@ src/game/guide_rules.h:131:         else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
	str	r3, [fp, #396]	@ _338,
	b	.L1091		@
.L1332:
@ src/game/guide_rules.h:254:     } else if(g->guide_step==5 && (keys&KEY_SELECT)) {
	ldr	r2, [fp, #332]	@ _942, g_44(D)->guide_step
@ src/game/guide_rules.h:254:     } else if(g->guide_step==5 && (keys&KEY_SELECT)) {
	cmp	r2, #5	@ _942,
	beq	.L2145		@,
.L1334:
@ src/game/guide_rules.h:258:     } else if (keys&KEY_START) finish_briefing(g,0);
	cmp	r1, #0	@ _2267,
	bne	.L2146		@,
@ src/game/guide_rules.h:259:     else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
	ldr	r3, [fp, #332]	@ _949, g_44(D)->guide_step
@ src/game/guide_rules.h:259:     else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
	cmp	r3, #2	@ _949,
	beq	.L2147		@,
@ src/game/guide_rules.h:260:     else if (keys&KEY_A) {
	tst	r4, #1	@ keys,
	bne	.L1517		@,
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	tst	r4, #32	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	ldr	r3, [fp, #332]	@ _967, g_44(D)->guide_step
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	cmp	r3, #0	@ _967,
	beq	.L1370		@,
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	ldr	r3, [fp, #332]	@ _968, g_44(D)->guide_step
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	cmp	r3, #2	@ _968,
	beq	.L1370		@,
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	ldr	r3, [fp, #332]	@ _969, g_44(D)->guide_step
@ src/game/guide_rules.h:267:     } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
	cmp	r3, #6	@ _969,
	beq	.L1370		@,
@ src/game/guide_rules.h:268:         g->guide_step--; /* replay the previous line */
	ldr	r3, [fp, #332]	@ _970, g_44(D)->guide_step
@ src/game/guide_rules.h:268:         g->guide_step--; /* replay the previous line */
	sub	r3, r3, #1	@ _971, _970,
	str	r3, [fp, #332]	@ _971, g_44(D)->guide_step
	b	.L1382		@
.L2136:
@ src/game/guide_rules.h:228:         if (keys&KEY_B) {
	cmp	r3, #0	@ n,
	bne	.L2148		@,
@ src/game/guide_rules.h:233:         if (keys&KEY_START) { sea_board(g); return 1; }
	cmp	r1, #0	@ _2267,
	bne	.L1330		@,
@ src/game/guide_rules.h:234:         if (keys&KEY_A) {
	tst	r4, #1	@ keys,
@ src/game/guide_rules.h:235:             if (g->guide_step<6) { g->guide_step++; return 1; }
	ldr	r3, [fp, #332]	@ _927,
@ src/game/guide_rules.h:234:         if (keys&KEY_A) {
	beq	.L1329		@,
@ src/game/guide_rules.h:235:             if (g->guide_step<6) { g->guide_step++; return 1; }
	cmp	r3, #5	@ _927,
	bhi	.L1330		@,
@ src/game/guide_rules.h:235:             if (g->guide_step<6) { g->guide_step++; return 1; }
	ldr	r3, [fp, #332]	@ _928, g_44(D)->guide_step
@ src/game/guide_rules.h:235:             if (g->guide_step<6) { g->guide_step++; return 1; }
	add	r3, r3, #1	@ _929, _928,
	str	r3, [fp, #332]	@ _929, g_44(D)->guide_step
	b	.L1382		@
.L2141:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _853,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r3, r3, #1	@ _858, _853,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subeq	r3, r2, #1	@ _858, rows,
	b	.L1265		@
.L2103:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _1465, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _1465, MEM <volatile uint32_t> [(volatile struct GameState *)_1513 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1470		@
.L2137:
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #124]	@ _445, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #11	@ _445,
	bhi	.L1121		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r0, [fp, #124]	@ _446, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #212]	@ _447, MEM[(const volatile struct GameState *)g_44(D)].trip_region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r0, r3	@ _446, _447
	bne	.L1121		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #208]	@ _448, MEM[(const volatile struct GameState *)g_44(D)].journal_return
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #1	@ _448,
	bne	.L1121		@,
	mov	r0, fp	@, g
	str	r2, [sp, #12]	@ _394, %sfp
	bl	plan_options.part.0		@
	mov	r1, r0	@ _387, tmp2555
	ldr	r2, [sp, #12]	@ _394, %sfp
.L1121:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	mov	r0, #4	@ ivtmp_1580,
.L1124:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r2, #0	@ _394,
@ src/game/expedition.h:203:                 g->wish=book_next(g->wish,4,left);
	ldr	r3, [fp, #816]	@ _406, g_44(D)->wish
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	beq	.L1122		@,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #0	@ _406,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	subne	r3, r3, #1	@ _408, _406,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	moveq	r3, #3	@ _408,
.L1123:
@ src/game/expedition.h:203:                 g->wish=book_next(g->wish,4,left);
	str	r3, [fp, #816]	@ _408, g_44(D)->wish
@ src/game/expedition.h:204:                 if(options&(1u<<g->wish))break;
	ldr	r3, [fp, #816]	@ _410, g_44(D)->wish
@ src/game/expedition.h:204:                 if(options&(1u<<g->wish))break;
	lsr	r3, r1, r3	@ _411, _387, _410
@ src/game/expedition.h:204:                 if(options&(1u<<g->wish))break;
	tst	r3, #1	@ _411,
	bne	.L1382		@,
@ src/game/expedition.h:202:             for(unsigned j=0;j<4;j++) {
	subs	r0, r0, #1	@ ivtmp_1580, ivtmp_1580,
	bne	.L1124		@,
	b	.L1382		@
.L1122:
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	add	r3, r3, #1	@ _408, _406,
@ src/game/expedition.h:188:     return left?(i?i-1:n-1):(i+1<n?i+1:0);
	cmp	r3, #4	@ _408,
	movcs	r3, #0	@ _408,
	b	.L1123		@
.L2140:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r3, [fp, #360]	@ _807, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r3, [r2, #664]	@ _807, MEM <volatile uint32_t> [(volatile struct GameState *)_2311 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1229		@
.L1412:
@ src/game/expedition.h:160:         if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
	cmp	r3, #3	@ goal,
	bne	.L1410		@,
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	ldr	r3, [fp, #844]	@ _1395, g_44(D)->trip_hits
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	ands	r3, r3, #7	@ _1397, _1395,
	movne	r3, #1	@ _1397,
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	ldr	r2, [fp, #844]	@ _1399, g_44(D)->trip_hits
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	and	r2, r2, #56	@ _1401, _1399,
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	cmp	r2, #0	@ _1401,
	addne	r3, r3, #1	@,, _1403, _1397
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	ldr	r2, [fp, #844]	@ _1404, g_44(D)->trip_hits
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	and	r2, r2, #448	@ _1406, _1404,
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	cmp	r2, #0	@ _1406,
	addne	r3, r3, #1	@,, _1408, _1403
@ src/game/expedition.h:161:            (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
	cmp	r3, #1	@ _1408,
	ble	.L1410		@,
.L1414:
@ src/game/expedition.h:162:             g->challenge_done=1;g->score+=4;g->photo_flags|=2;
	mov	r3, #1	@ tmp2272,
	str	r3, [fp, #832]	@ tmp2272, g_44(D)->challenge_done
@ src/game/expedition.h:162:             g->challenge_done=1;g->score+=4;g->photo_flags|=2;
	ldr	r3, [fp, #28]	@ _1409, g_44(D)->score
@ src/game/expedition.h:162:             g->challenge_done=1;g->score+=4;g->photo_flags|=2;
	add	r3, r3, #4	@ _1410, _1409,
	str	r3, [fp, #28]	@ _1410, g_44(D)->score
@ src/game/expedition.h:162:             g->challenge_done=1;g->score+=4;g->photo_flags|=2;
	ldr	r3, [fp, #808]	@ _1411, g_44(D)->photo_flags
@ src/game/expedition.h:162:             g->challenge_done=1;g->score+=4;g->photo_flags|=2;
	orr	r3, r3, #2	@ _1412, _1411,
	str	r3, [fp, #808]	@ _1412, g_44(D)->photo_flags
	b	.L1410		@
.L2135:
@ src/game/guide_rules.h:210:             if (g->guide_step==7) {
	ldr	r3, [fp, #332]	@ _912, g_44(D)->guide_step
@ src/game/guide_rules.h:210:             if (g->guide_step==7) {
	cmp	r3, #7	@ _912,
@ src/game/guide_rules.h:217:             } else g->guide_step++;
	ldrne	r3, [fp, #332]	@ _917, g_44(D)->guide_step
@ src/game/guide_rules.h:217:             } else g->guide_step++;
	addne	r3, r3, #1	@ _918, _917,
	strne	r3, [fp, #332]	@ _918, g_44(D)->guide_step
@ src/game/guide_rules.h:210:             if (g->guide_step==7) {
	bne	.L1382		@,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #124]	@ _1039, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	cmp	r3, #11	@ _1039,
	bhi	.L1311		@,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	mov	r1, #1	@ tmp1985,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #204]	@ _1040, MEM[(const volatile struct GameState *)g_44(D)].cleared_mask
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r0, [fp, #124]	@ _1041, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ands	r3, r3, r1, lsl r0	@, tmp2595, _1040, tmp1985,
	beq	.L1311		@,
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r3, [fp, #368]	@ _1044, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ldr	r0, [fp, #124]	@ _1045, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/reward.h:125:     return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
	ands	r3, r3, r1, lsl r0	@, tmp2596, _1044, tmp1985,
	bne	.L1311		@,
@ src/game/reward.h:135:     switch (g->region) {
	ldr	r3, [fp, #124]	@ _1030, g_44(D)->region
@ src/game/reward.h:135:     switch (g->region) {
	ldr	r1, .L2155+12	@ tmp1990,
	cmp	r3, #11	@ _1030,
	bhi	.L1312		@
	add	r3, r3, r3	@ tmp2597, _1030
	ldrh	r3, [r1, r3]	@ tmp2597, tmp1990
	add	pc, pc, r3, lsl #2	@ tmp2597
.Lrtx1314:
	nop	
	.section	.rodata
	.align	1
.L1314:
	.2byte	(.L1323-.Lrtx1314-4)/4
	.2byte	(.L1312-.Lrtx1314-4)/4
	.2byte	(.L1322-.Lrtx1314-4)/4
	.2byte	(.L1321-.Lrtx1314-4)/4
	.2byte	(.L1312-.Lrtx1314-4)/4
	.2byte	(.L1320-.Lrtx1314-4)/4
	.2byte	(.L1319-.Lrtx1314-4)/4
	.2byte	(.L1318-.Lrtx1314-4)/4
	.2byte	(.L1317-.Lrtx1314-4)/4
	.2byte	(.L1316-.Lrtx1314-4)/4
	.2byte	(.L1315-.Lrtx1314-4)/4
	.2byte	(.L1313-.Lrtx1314-4)/4
	.text
	.p2align 2
.L1182:
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	str	r3, [fp, #272]	@ i, g_44(D)->badge_banner_id
@ src/game/rules.c:171:     for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
	b	.L1184		@
.L2111:
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	cmp	r3, #0	@ _260,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	subne	r3, r3, #1	@ _263, _260,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	moveq	r3, #4	@ _263,
	b	.L1368		@
.L2104:
@ src/game/campaign.h:92:             if (++g->time_chain == 2) {
	ldr	r3, [fp, #248]	@ _1255, g_44(D)->time_chain
@ src/game/campaign.h:92:             if (++g->time_chain == 2) {
	add	r3, r3, #1	@ _1256, _1255,
@ src/game/campaign.h:92:             if (++g->time_chain == 2) {
	cmp	r3, #2	@ _1256,
	str	r3, [fp, #248]	@ _1256, g_44(D)->time_chain
	bne	.L1420		@,
@ src/game/campaign.h:63:     g->energy += amount;
	ldr	r3, [fp, #16]	@ _1257, g_44(D)->energy
@ src/game/campaign.h:63:     g->energy += amount;
	add	r3, r3, #2	@ _1258, _1257,
	str	r3, [fp, #16]	@ _1258, g_44(D)->energy
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	ldr	r3, [fp, #16]	@ _1259, g_44(D)->energy
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	cmp	r3, #9	@ _1259,
@ src/game/campaign.h:64:     if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
	movhi	r3, #9	@ tmp2310,
	strhi	r3, [fp, #16]	@ tmp2310, g_44(D)->energy
	b	.L1430		@
.L2086:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [fp, #360]	@ _659, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r1, [r3, #664]	@ _659, MEM <volatile uint32_t> [(volatile struct GameState *)_1093 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1178		@
.L2156:
	.align	2
.L2155:
	.word	.LANCHOR0
	.word	1664525
	.word	1013904223
	.word	.L1314
	.word	.LANCHOR0
.L2098:
@ src/game/expedition.h:153:         if(!(g->trip_marks&bit) && local_scene(g,pose,gold)) {
	mov	r0, fp	@, g
	ldr	r2, [sp, #32]	@, %sfp
	ldr	r1, [sp, #24]	@, %sfp
	str	r3, [sp, #36]	@ bit, %sfp
	bl	local_scene		@
@ src/game/expedition.h:153:         if(!(g->trip_marks&bit) && local_scene(g,pose,gold)) {
	cmp	r0, #0	@ tmp2578,
	beq	.L1407		@,
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	ldr	r2, [fp, #776]	@ _1370, g_44(D)->trip_marks
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	ldr	r3, [sp, #36]	@ bit, %sfp
	orr	r2, r3, r2	@ _1371, bit, _1370
	str	r2, [fp, #776]	@ _1371, g_44(D)->trip_marks
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	ldr	r2, [fp, #772]	@ _1372, g_44(D)->trail_marks
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	orr	r3, r3, r2	@ _1373, bit, _1372
	str	r3, [fp, #772]	@ _1373, g_44(D)->trail_marks
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	ldr	r3, [fp, #28]	@ _1374, g_44(D)->score
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	add	r3, r3, #5	@ _1375, _1374,
	str	r3, [fp, #28]	@ _1375, g_44(D)->score
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	ldr	r3, [fp, #808]	@ _1376, g_44(D)->photo_flags
@ src/game/expedition.h:154:             g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
	orr	r3, r3, #1	@ _1377, _1376,
	str	r3, [fp, #808]	@ _1377, g_44(D)->photo_flags
	b	.L1407		@
.L2087:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _673, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _673, MEM <volatile uint32_t> [(volatile struct GameState *)_1443 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1187		@
.L1197:
@ src/game/campaign.h:382:         g->trail_solved=g->trail_mode;
	ldr	r3, [fp, #764]	@ _925, g_44(D)->trail_mode
@ src/game/campaign.h:383:         rules_watch_attempt(g);
	mov	r0, fp	@, g
@ src/game/campaign.h:382:         g->trail_solved=g->trail_mode;
	str	r3, [fp, #768]	@ _925, g_44(D)->trail_solved
@ src/game/campaign.h:383:         rules_watch_attempt(g);
	bl	rules_watch_attempt		@
	b	.L1513		@
.L2149:
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	mov	r0, fp	@, g
	bl	crew_offer_due		@
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	cmp	r0, #0	@ tmp2568,
	beq	.L1352		@,
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	mov	r1, #1	@ tmp2094,
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	ldr	r2, [fp, #124]	@ _958, g_44(D)->region
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	ldr	r3, [fp, #420]	@ _960, g_44(D)->crew
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	orr	r3, r3, r1, lsl r2	@ _961, _960, tmp2094,
	str	r3, [fp, #420]	@ _961, g_44(D)->crew
.L1352:
@ src/game/guide_rules.h:252:         if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */
	mov	r1, #1	@,
	mov	r0, fp	@, g
	bl	finish_briefing		@
	b	.L1382		@
.L2143:
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	cmp	r3, #0	@ _255,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	subne	r3, r3, #1	@ _258, _255,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	moveq	r3, #6	@ _258,
	b	.L1366		@
.L1089:
@ src/game/guide_rules.h:129:             g->menu_screen=MENU_IMPORT;return 1;
	mov	r3, #9	@ tmp1549,
	str	r3, [fp, #392]	@ tmp1549, g_44(D)->menu_screen
@ src/game/guide_rules.h:129:             g->menu_screen=MENU_IMPORT;return 1;
	b	.L1382		@
.L2144:
@ src/game/guide_rules.h:125:         } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
	ldr	r3, [fp, #384]	@ _327, g_44(D)->pause_return
@ src/game/guide_rules.h:125:         } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
	cmp	r3, #0	@ _327,
	beq	.L1370		@,
@ src/game/guide_rules.h:125:         } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
	ldr	r3, [fp, #384]	@ _328, g_44(D)->pause_return
@ src/game/guide_rules.h:125:         } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
	cmp	r3, #17	@ _328,
	beq	.L1370		@,
@ src/game/guide_rules.h:126:         else if(screen==1 && g->save_slots[g->menu_row]) {
	ldr	r3, [fp, #388]	@ _329, g_44(D)->menu_row
@ src/game/guide_rules.h:126:         else if(screen==1 && g->save_slots[g->menu_row]) {
	add	r3, r3, #100	@ tmp1539, _329,
	add	r3, fp, r3, lsl #2	@ tmp1540, g, tmp1539,
	ldr	r3, [r3, #4]	@ _330, g_44(D)->save_slots[_329]
@ src/game/guide_rules.h:126:         else if(screen==1 && g->save_slots[g->menu_row]) {
	cmp	r3, #0	@ _330,
@ src/game/guide_rules.h:127:             g->menu_screen=MENU_REPLACE;return 1;
	movne	r3, #10	@ tmp1542,
	strne	r3, [fp, #392]	@ tmp1542, g_44(D)->menu_screen
@ src/game/guide_rules.h:126:         else if(screen==1 && g->save_slots[g->menu_row]) {
	bne	.L1382		@,
@ src/game/guide_rules.h:130:         } else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
	mov	r3, #3	@ tmp1550,
	str	r3, [fp, #392]	@ tmp1550, g_44(D)->menu_screen
@ src/game/guide_rules.h:130:         } else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
	ldr	r3, [fp, #388]	@ _335, g_44(D)->menu_row
@ src/game/guide_rules.h:130:         } else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
	orr	r3, r3, #256	@ _336, _335,
@ src/game/guide_rules.h:130:         } else if (screen==1) { g->menu_screen=3; g->save_request=(1u<<8)|g->menu_row; }
	str	r3, [fp, #396]	@ _336,
	b	.L1091		@
.L1557:
@ src/game/field_activity.h:24:     if(g->time==1 && action!=FIELD_FORAGE) return FIELD_REST;
	mov	r2, #2	@ action,
	str	r2, [sp, #24]	@ action, %sfp
	b	.L1400		@
.L1131:
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #124]	@ _451, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #11	@ _451,
	bhi	.L1132		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r2, [fp, #124]	@ _452, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #212]	@ _453, MEM[(const volatile struct GameState *)g_44(D)].trip_region
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r2, r3	@ _452, _453
	bne	.L1132		@,
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	ldr	r3, [fp, #208]	@ _454, MEM[(const volatile struct GameState *)g_44(D)].journal_return
@ src/game/expedition.h:170:     if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
	cmp	r3, #1	@ _454,
	bne	.L1132		@,
	mov	r0, fp	@, g
	bl	plan_options.part.0		@
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	ldr	r3, [fp, #816]	@ _439, g_44(D)->wish
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	lsr	r3, r0, r3	@ _440, tmp2556, _439
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	tst	r3, #1	@ _440,
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	ldrne	r3, [fp, #816]	@ _442, g_44(D)->wish
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	addne	r3, r3, #1	@ _443, _442,
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	strne	r3, [fp, #828]	@ _443, g_44(D)->challenge_slot
	b	.L1382		@
.L2115:
@ src/game/guide_rules.h:117:                 if(g->pause_return==TITLE || g->pause_return==ABOUT)return 0;
	ldr	r3, [fp, #384]	@ _316, g_44(D)->pause_return
@ src/game/guide_rules.h:117:                 if(g->pause_return==TITLE || g->pause_return==ABOUT)return 0;
	cmp	r3, #0	@ _316,
	beq	.L1370		@,
@ src/game/guide_rules.h:117:                 if(g->pause_return==TITLE || g->pause_return==ABOUT)return 0;
	ldr	r3, [fp, #384]	@ _317, g_44(D)->pause_return
@ src/game/guide_rules.h:117:                 if(g->pause_return==TITLE || g->pause_return==ABOUT)return 0;
	cmp	r3, #17	@ _317,
	beq	.L1370		@,
@ src/game/guide_rules.h:118:                 g->menu_screen=6; g->save_request=(4u<<8); }
	mov	r3, #6	@ tmp1528,
	str	r3, [fp, #392]	@ tmp1528,
@ src/game/guide_rules.h:118:                 g->menu_screen=6; g->save_request=(4u<<8); }
	mov	r3, #1024	@ tmp1529,
	str	r3, [fp, #396]	@ tmp1529,
	b	.L1080		@
.L1348:
@ src/game/guide_rules.h:260:     else if (keys&KEY_A) {
	tst	r4, #1	@ keys,
	beq	.L1370		@,
.L1517:
@ src/game/guide_rules.h:261:         if (g->guide_step==2) g->branch=g->reply;
	ldr	r3, [fp, #332]	@ _954, g_44(D)->guide_step
@ src/game/guide_rules.h:261:         if (g->guide_step==2) g->branch=g->reply;
	cmp	r3, #2	@ _954,
@ src/game/guide_rules.h:261:         if (g->guide_step==2) g->branch=g->reply;
	ldreq	r3, [fp, #336]	@ _955, g_44(D)->reply
@ src/game/guide_rules.h:261:         if (g->guide_step==2) g->branch=g->reply;
	streq	r3, [fp, #340]	@ _955, g_44(D)->branch
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	ldr	r3, [fp, #332]	@ _956, g_44(D)->guide_step
@ src/game/guide_rules.h:262:         if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
	cmp	r3, #6	@ _956,
	beq	.L2149		@,
@ src/game/guide_rules.h:263:         else if (g->guide_step==5) {
	ldr	r3, [fp, #332]	@ _962, g_44(D)->guide_step
@ src/game/guide_rules.h:263:         else if (g->guide_step==5) {
	cmp	r3, #5	@ _962,
@ src/game/guide_rules.h:266:         } else g->guide_step++;
	ldrne	r3, [fp, #332]	@ _964, g_44(D)->guide_step
@ src/game/guide_rules.h:266:         } else g->guide_step++;
	addne	r3, r3, #1	@ _965, _964,
	strne	r3, [fp, #332]	@ _965, g_44(D)->guide_step
@ src/game/guide_rules.h:263:         else if (g->guide_step==5) {
	bne	.L1382		@,
@ src/game/guide_rules.h:264:             if (crew_offer_due(g)) g->guide_step=6;
	mov	r0, fp	@, g
	bl	crew_offer_due		@
@ src/game/guide_rules.h:264:             if (crew_offer_due(g)) g->guide_step=6;
	cmp	r0, #0	@ tmp2569,
	beq	.L1352		@,
@ src/game/guide_rules.h:264:             if (crew_offer_due(g)) g->guide_step=6;
	mov	r3, #6	@ tmp2095,
	str	r3, [fp, #332]	@ tmp2095, g_44(D)->guide_step
	b	.L1382		@
.L2147:
@ src/game/guide_rules.h:259:     else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
	tst	r4, #240	@ keys,
	beq	.L1348		@,
@ src/game/guide_rules.h:259:     else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
	ldr	r3, [fp, #336]	@ _951, g_44(D)->reply
@ src/game/guide_rules.h:259:     else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
	eor	r3, r3, #1	@ _952, _951,
	str	r3, [fp, #336]	@ _952, g_44(D)->reply
	b	.L1382		@
.L1329:
@ src/game/guide_rules.h:239:         if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) {
	cmp	r3, #2	@ _930,
	beq	.L2150		@,
@ src/game/guide_rules.h:244:         if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
	tst	r4, #32	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:244:         if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
	ldr	r3, [fp, #332]	@ _936, g_44(D)->guide_step
@ src/game/guide_rules.h:244:         if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
	cmp	r3, #0	@ _936,
	beq	.L1370		@,
@ src/game/guide_rules.h:244:         if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
	ldr	r3, [fp, #332]	@ _937, g_44(D)->guide_step
@ src/game/guide_rules.h:244:         if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
	cmp	r3, #2	@ _937,
	beq	.L1370		@,
@ src/game/guide_rules.h:245:             g->guide_step--;
	ldr	r3, [fp, #332]	@ _938, g_44(D)->guide_step
@ src/game/guide_rules.h:245:             g->guide_step--;
	sub	r3, r3, #1	@ _939, _938,
	str	r3, [fp, #332]	@ _939, g_44(D)->guide_step
@ src/game/guide_rules.h:246:             g->reply=g->branch=0;
	str	r1, [fp, #340]	@ _2267, g_44(D)->branch
@ src/game/guide_rules.h:246:             g->reply=g->branch=0;
	str	r1, [fp, #336]	@ _2267, g_44(D)->reply
	b	.L1382		@
.L2146:
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r2, [fp, #212]	@ _1107, g_44(D)->trip_region
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r3, [fp, #124]	@ _1108, g_44(D)->region
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	cmp	r2, r3	@ _1107, _1108
@ src/game/guide_rules.h:15:     else g->phase = PLAY;
	moveq	r3, #1	@ tmp2087,
	streq	r3, [fp, #4]	@ tmp2087, g_44(D)->phase
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	movne	r0, fp	@, g
	blne	start_trip		@
.L1346:
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	mov	r3, #0	@ tmp2088,
	str	r3, [fp, #340]	@ tmp2088, g_44(D)->branch
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r3, [fp, #336]	@ tmp2088, g_44(D)->reply
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r3, [fp, #332]	@ tmp2088, g_44(D)->guide_step
	b	.L1382		@
.L1330:
@ src/game/guide_rules.h:233:         if (keys&KEY_START) { sea_board(g); return 1; }
	mov	r0, fp	@, g
	bl	sea_board		@
	b	.L1382		@
.L2148:
@ src/game/guide_rules.h:229:             g->guide_step=g->reply=g->branch=0;
	mov	r3, #0	@ tmp2013,
@ src/game/guide_rules.h:230:             g->phase=OVERWORLD;
	mov	r2, #7	@ tmp2016,
@ src/game/guide_rules.h:229:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #340]	@ tmp2013, g_44(D)->branch
@ src/game/guide_rules.h:229:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #336]	@ tmp2013, g_44(D)->reply
@ src/game/guide_rules.h:229:             g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #332]	@ tmp2013, g_44(D)->guide_step
@ src/game/guide_rules.h:230:             g->phase=OVERWORLD;
	str	r2, [fp, #4]	@ tmp2016, g_44(D)->phase
	b	.L1382		@
.L2145:
@ src/game/guide_rules.h:254:     } else if(g->guide_step==5 && (keys&KEY_SELECT)) {
	tst	r4, #4	@ keys,
	beq	.L1334		@,
@ src/game/guide_rules.h:255:         unsigned target=guide_subject(g->region,g->branch);
	ldr	r2, [fp, #124]	@ _944, g_44(D)->region
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	ldr	r1, .L2155+16	@ tmp2520,
	add	r2, r1, r2, lsl #1	@ tmp2029, tmp2520, _944,
	str	r1, [sp, #16]	@ tmp2520, %sfp
@ src/game/guide_rules.h:255:         unsigned target=guide_subject(g->region,g->branch);
	ldr	r1, [fp, #340]	@ _945, g_44(D)->branch
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	add	r2, r2, r1	@ tmp2030, tmp2029, _945
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r0, [fp, #212]	@ _1077, g_44(D)->trip_region
@ src/game/guide_rules.h:10:     return subjects[province][reply];
	ldrb	r1, [r2, #1456]	@ zero_extendqisi2	@ _947, subjects[_944][_945]
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	ldr	r2, [fp, #124]	@ _1078, g_44(D)->region
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	cmp	r0, r2	@ _1077, _1078
@ src/game/guide_rules.h:15:     else g->phase = PLAY;
	moveq	r2, #1	@ tmp2032,
	streq	r2, [fp, #4]	@ tmp2032, g_44(D)->phase
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	beq	.L1336		@,
@ src/game/guide_rules.h:14:     if (g->trip_region != g->region) start_trip(g);
	mov	r0, fp	@, g
	str	r3, [sp, #20]	@ n, %sfp
	str	r1, [sp, #12]	@ _947, %sfp
	bl	start_trip		@
	ldr	r1, [sp, #12]	@ _947, %sfp
	ldr	r3, [sp, #20]	@ n, %sfp
.L1336:
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	mov	r2, #0	@ tmp2033,
	str	r2, [fp, #340]	@ tmp2033, g_44(D)->branch
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r2, [fp, #336]	@ tmp2033, g_44(D)->reply
@ src/game/guide_rules.h:27:     g->guide_step = g->reply = g->branch = 0;
	str	r2, [fp, #332]	@ tmp2033, g_44(D)->guide_step
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	ldr	r0, [fp, #212]	@ _1057, MEM[(const volatile struct GameState *)g_44(D)].trip_region
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	ldr	r2, [fp, #124]	@ _1058, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/expedition.h:105:     if(g->trip_region!=g->region)return target;
	cmp	r0, r2	@ _1057, _1058
	bne	.L1337		@,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	str	r8, [sp, #12]	@ map, %sfp
	str	r4, [sp, #20]	@ keys, %sfp
	mov	r8, r3	@ n, n
	mov	r4, r1	@ _947, _947
.L1340:
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	add	r0, r4, r8	@, _947, n
	mov	r1, #9	@,
	bl	__aeabi_uidivmod		@
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mov	r2, #1	@ tmp2048,
@ src/game/expedition.h:107:         unsigned s=(target+n)%9;
	mov	ip, r1	@ s_1096, tmp2567
@ src/game/expedition.h:108:         const Bird *b=&birds[region_species(g->region,s)];
	ldr	r1, [fp, #124]	@ _1097, MEM[(const volatile struct GameState *)g_44(D)].region
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	r3, [sp, #16]	@ tmp2520, %sfp
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r0, [fp, #32]	@ _1100, MEM[(const volatile struct GameState *)g_44(D)].seen
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r1, r1, r1, lsl #3	@ tmp2054, _1097, _1097,
	add	r1, r3, r1	@ tmp2055, tmp2520, tmp2054
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ands	r0, r0, r2, lsl ip	@, tmp2598, _1100, tmp2048,
@ src/game/expedition.h:106:     for(unsigned n=0;n<9;n++) {
	add	r8, r8, #1	@ n, n,
@ src/game/species_data.h:64:     return visits[region][slot];
	add	r1, r1, ip	@ tmp2056, tmp2055, s_1096
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	bne	.L1338		@,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mov	r0, #24	@ tmp2972,
@ src/game/species_data.h:64:     return visits[region][slot];
	ldrb	r1, [r1, #1336]	@ zero_extendqisi2	@ _1099, visits[_1097][s_1096]
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mla	r3, r0, r1, r3	@ tmp2062, tmp2972, _1099, tmp2062
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r1, [fp, #24]	@ _1104, MEM[(const volatile struct GameState *)g_44(D)].time
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	ldr	r0, [r3, #420]	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1099].preferred, MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1099].preferred
	cmp	r0, r1	@ MEM <const struct Bird[39]> [(const struct Bird *)&birds][_1099].preferred, _1104
	bcs	.L1339		@,
.L1338:
@ src/game/expedition.h:106:     for(unsigned n=0;n<9;n++) {
	cmp	r8, #9	@ n,
	bne	.L1340		@,
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r3, [fp, #124]	@ _709, g_44(D)->region
	add	r3, fp, r3, lsl #2	@ _1048, g, _709,
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r2, [r3, #1320]	@ _2277, MEM <volatile uint32_t> [(volatile struct GameState *)_1048 + 1320B]
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	orr	r2, r2, #1	@ _2230, _2277,
	ldr	r8, [sp, #12]	@ map, %sfp
	ldr	r4, [sp, #20]	@ keys, %sfp
	str	r2, [r3, #1320]	@ _2230, MEM <volatile uint32_t> [(volatile struct GameState *)_1048 + 1320B]
.L1516:
@ src/game/expedition.h:116:     if(s>=9){g->reminder=0;return;}
	mov	r3, #0	@ tmp2066,
	str	r3, [fp, #780]	@ tmp2066, g_44(D)->reminder
	b	.L1382		@
.L1337:
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r3, [fp, #124]	@ _1060, g_44(D)->region
	add	r3, fp, r3, lsl #2	@ _2291, g, _1060,
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r2, [r3, #1320]	@ _1061, MEM <volatile uint32_t> [(volatile struct GameState *)_2291 + 1320B]
@ src/game/expedition.h:116:     if(s>=9){g->reminder=0;return;}
	cmp	r1, #8	@ _947,
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	orr	r2, r2, #1	@ _1062, _1061,
	str	r2, [r3, #1320]	@ _1062, MEM <volatile uint32_t> [(volatile struct GameState *)_2291 + 1320B]
@ src/game/expedition.h:116:     if(s>=9){g->reminder=0;return;}
	bhi	.L1516		@,
.L1342:
@ src/game/expedition.h:118:     if(g->time==birds[region_species(g->region,s)].preferred) {
	mov	r0, #24	@ tmp2078,
@ src/game/expedition.h:117:     g->reminder=s+1;g->reminder_map=g->region;
	add	r3, r1, #1	@ _1064, _947,
@ src/game/expedition.h:117:     g->reminder=s+1;g->reminder_map=g->region;
	str	r3, [fp, #780]	@ _1064, g_44(D)->reminder
@ src/game/expedition.h:117:     g->reminder=s+1;g->reminder_map=g->region;
	ldr	r3, [fp, #124]	@ _1065, g_44(D)->region
@ src/game/expedition.h:117:     g->reminder=s+1;g->reminder_map=g->region;
	str	r3, [fp, #784]	@ _1065, g_44(D)->reminder_map
@ src/game/expedition.h:118:     if(g->time==birds[region_species(g->region,s)].preferred) {
	ldr	r2, [fp, #24]	@ _1066, g_44(D)->time
@ src/game/expedition.h:118:     if(g->time==birds[region_species(g->region,s)].preferred) {
	ldr	r3, [fp, #124]	@ _1067, g_44(D)->region
@ src/game/species_data.h:64:     return visits[region][slot];
	ldr	ip, [sp, #16]	@ tmp2520, %sfp
	add	r3, r3, r3, lsl #3	@ tmp2071, _1067, _1067,
	add	r3, ip, r3	@ tmp2072, tmp2520, tmp2071
	add	r3, r3, r1	@ tmp2073, tmp2072, _947
	ldrb	r3, [r3, #1336]	@ zero_extendqisi2	@ _1069, visits[_1067][_1527]
@ src/game/expedition.h:118:     if(g->time==birds[region_species(g->region,s)].preferred) {
	mla	ip, r0, r3, ip	@ tmp2079, tmp2078, _1069, tmp2079
@ src/game/expedition.h:118:     if(g->time==birds[region_species(g->region,s)].preferred) {
	ldr	r3, [ip, #420]	@ birds[_1069].preferred, birds[_1069].preferred
	cmp	r2, r3	@ _1066, birds[_1069].preferred
	bne	.L1382		@,
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	cmp	r1, #5	@ _947,
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	movhi	r3, #2	@ iftmp.148_1073,
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	bhi	.L1343		@,
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	cmp	r1, #2	@ _947,
	movls	r3, #0	@ iftmp.148_1073,
	movhi	r3, #1	@ iftmp.148_1073,
.L1343:
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	str	r3, [fp, #8]	@ iftmp.148_1073, g_44(D)->habitat
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	ldr	r3, [fp, #8]	@ _1074, g_44(D)->habitat
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	add	r3, r3, r3, lsl #1	@ _1075, _1074, _1074,
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	sub	r3, r1, r3	@ _1076, _947, _1075
@ src/game/expedition.h:119:         g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
	str	r3, [fp, #12]	@ _1076, g_44(D)->selection
	b	.L1382		@
.L1287:
@ src/game/reward.h:187:     if (g->reward_flags&(1u<<7)) n++;
	ldr	r2, [fp, #368]	@ _1278, MEM[(const volatile struct GameState *)g_44(D)].reward_flags
.L1290:
@ src/game/reward.h:188:     if (g->reward_flags&(1u<<9)) n++;
	ldr	r2, [fp, #368]	@ _183,
.L1291:
@ src/game/guide_rules.h:182:                 if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
	mov	r2, #1	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:182:                 if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
	ldr	r1, [fp, #376]	@ _889, g_44(D)->pin
@ src/game/guide_rules.h:182:                 if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
	bl	reward_cycle_value		@
@ src/game/guide_rules.h:182:                 if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
	str	r0, [fp, #376]	@ _890, g_44(D)->pin
	b	.L1382		@
.L2127:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _864,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r3, r3, #1	@ _866, _864,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	moveq	r3, #1	@ _866,
	b	.L1276		@
.L1313:
@ src/game/reward.h:145:     case 11: g->bonus_track|=1u<<11; break;
	ldr	r3, [fp, #380]	@ _1033, g_44(D)->bonus_track
@ src/game/reward.h:145:     case 11: g->bonus_track|=1u<<11; break;
	orr	r3, r3, #2048	@ _1034, _1033,
	str	r3, [fp, #380]	@ _1034,
.L1312:
@ src/game/reward.h:148:     g->reward_flags |= 1u<<g->region;
	mov	r0, #1	@ tmp2000,
@ src/game/reward.h:148:     g->reward_flags |= 1u<<g->region;
	ldr	r1, [fp, #124]	@ _1035, g_44(D)->region
@ src/game/reward.h:148:     g->reward_flags |= 1u<<g->region;
	ldr	r3, [fp, #368]	@ _1037, g_44(D)->reward_flags
@ src/game/reward.h:148:     g->reward_flags |= 1u<<g->region;
	orr	r3, r3, r0, lsl r1	@ _1038, _1037, tmp2000,
	str	r3, [fp, #368]	@ _1038, g_44(D)->reward_flags
.L1311:
@ src/game/guide_rules.h:212:                 if(g->region<REGION_COUNT)g->friends[g->region]|=2;
	ldr	r3, [fp, #124]	@ _913, g_44(D)->region
@ src/game/guide_rules.h:212:                 if(g->region<REGION_COUNT)g->friends[g->region]|=2;
	cmp	r3, #11	@ _913,
@ src/game/guide_rules.h:212:                 if(g->region<REGION_COUNT)g->friends[g->region]|=2;
	ldrls	r3, [fp, #124]	@ _914, g_44(D)->region
	addls	r3, fp, r3, lsl #2	@ _2266, g, _914,
@ src/game/guide_rules.h:212:                 if(g->region<REGION_COUNT)g->friends[g->region]|=2;
	ldrls	r1, [r3, #1320]	@ _915, MEM <volatile uint32_t> [(volatile struct GameState *)_2266 + 1320B]
@ src/game/guide_rules.h:212:                 if(g->region<REGION_COUNT)g->friends[g->region]|=2;
	orrls	r1, r1, #2	@ _916, _915,
	strls	r1, [r3, #1320]	@ _916, MEM <volatile uint32_t> [(volatile struct GameState *)_2266 + 1320B]
@ src/game/guide_rules.h:214:                 g->focus_ticks=REWARD_TICKS;
	mov	r0, #24	@ tmp2005,
@ src/game/guide_rules.h:213:                 g->guide_step=g->reply=g->branch=0;
	mov	r3, #0	@ tmp2002,
@ src/game/guide_rules.h:215:                 g->phase=REWARD_ANIM;
	mov	r1, #18	@ tmp2006,
@ src/game/guide_rules.h:213:                 g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #340]	@ tmp2002, g_44(D)->branch
@ src/game/guide_rules.h:213:                 g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #336]	@ tmp2002, g_44(D)->reply
@ src/game/guide_rules.h:213:                 g->guide_step=g->reply=g->branch=0;
	str	r3, [fp, #332]	@ tmp2002, g_44(D)->guide_step
@ src/game/guide_rules.h:214:                 g->focus_ticks=REWARD_TICKS;
	str	r0, [fp, #60]	@ tmp2005, g_44(D)->focus_ticks
@ src/game/guide_rules.h:215:                 g->phase=REWARD_ANIM;
	str	r1, [fp, #4]	@ tmp2006, g_44(D)->phase
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _1049, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _1050, _1049,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _1051, _1050,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, r1	@ _1052, _1051,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _1052, g_44(D)->sound_event
.L1326:
	add	r3, fp, r2, lsl #2	@ _2274, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _1054, MEM <volatile uint32_t> [(volatile struct GameState *)_2274 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _1054,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2151		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1326		@,
	b	.L1382		@
.L1316:
@ src/game/reward.h:143:     case 9: g->pin=PRIZE_PIN_SNOW; break;
	mov	r3, #4	@ tmp1997,
	str	r3, [fp, #376]	@ tmp1997,
@ src/game/reward.h:143:     case 9: g->pin=PRIZE_PIN_SNOW; break;
	b	.L1312		@
.L1315:
@ src/game/reward.h:144:     case 10: g->filter=FILTER_INK; break;
	mov	r3, #4	@ tmp1998,
	str	r3, [fp, #372]	@ tmp1998,
@ src/game/reward.h:144:     case 10: g->filter=FILTER_INK; break;
	b	.L1312		@
.L1317:
@ src/game/reward.h:142:     case 8: g->filter=FILTER_SUNSET; break;
	mov	r3, #3	@ tmp1996,
	str	r3, [fp, #372]	@ tmp1996,
@ src/game/reward.h:142:     case 8: g->filter=FILTER_SUNSET; break;
	b	.L1312		@
.L2151:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _1055, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _1055, MEM <volatile uint32_t> [(volatile struct GameState *)_2274 + 664B]
	b	.L1382		@
.L1318:
@ src/game/reward.h:141:     case 7: g->pin=PRIZE_PIN_FEATHER; break;
	mov	r3, #3	@ tmp1995,
	str	r3, [fp, #376]	@ tmp1995,
@ src/game/reward.h:141:     case 7: g->pin=PRIZE_PIN_FEATHER; break;
	b	.L1312		@
.L1319:
@ src/game/reward.h:140:     case 6: g->bonus_track|=1u<<6; break;
	ldr	r3, [fp, #380]	@ _1031, g_44(D)->bonus_track
@ src/game/reward.h:140:     case 6: g->bonus_track|=1u<<6; break;
	orr	r3, r3, #64	@ _1032, _1031,
	str	r3, [fp, #380]	@ _1032,
@ src/game/reward.h:140:     case 6: g->bonus_track|=1u<<6; break;
	b	.L1312		@
.L1322:
@ src/game/reward.h:137:     case 2: g->filter=FILTER_SEPIA; break;
	mov	r3, #1	@ tmp1992,
	str	r3, [fp, #372]	@ tmp1992,
@ src/game/reward.h:137:     case 2: g->filter=FILTER_SEPIA; break;
	b	.L1312		@
.L1323:
@ src/game/reward.h:136:     case 0: g->pin=PRIZE_PIN_TIDE; break;
	mov	r3, #1	@ tmp1991,
	str	r3, [fp, #376]	@ tmp1991,
@ src/game/reward.h:136:     case 0: g->pin=PRIZE_PIN_TIDE; break;
	b	.L1312		@
.L1320:
@ src/game/reward.h:139:     case 5: g->filter=FILTER_MOON; break;
	mov	r3, #2	@ tmp1994,
	str	r3, [fp, #372]	@ tmp1994,
@ src/game/reward.h:139:     case 5: g->filter=FILTER_MOON; break;
	b	.L1312		@
.L1321:
@ src/game/reward.h:138:     case 3: g->pin=PRIZE_PIN_TEA; break;
	mov	r3, #2	@ tmp1993,
	str	r3, [fp, #376]	@ tmp1993,
@ src/game/reward.h:138:     case 3: g->pin=PRIZE_PIN_TEA; break;
	b	.L1312		@
.L2124:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _884,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r3, r3, #1	@ _886, _884,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	moveq	r3, #3	@ _886,
	b	.L1286		@
.L2125:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _872,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r2, r3, #1	@ _863, _872,
	b	.L1280		@
.L2138:
@ src/game/guide_rules.h:45:     g->menu_screen=source;
	mov	r3, #9	@ tmp2108,
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	mov	r1, #11	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:45:     g->menu_screen=source;
	str	r3, [fp, #392]	@ tmp2108, g_44(D)->menu_screen
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	bl	gift_next		@
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	mov	r2, #19	@ tmp2109,
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	str	r0, [fp, #388]	@ _1124, g_44(D)->menu_row
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	str	r2, [fp, #4]	@ tmp2109, g_44(D)->phase
@ src/game/guide_rules.h:48: }
	b	.L1382		@
.L2128:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r2, #0	@ _876,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r3, r2, #1	@ _882, _876,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subeq	r3, r1, #1	@ _882, iftmp.139_880,
	b	.L1284		@
.L2118:
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	mov	r2, #0	@,
	mov	r1, #11	@,
	mov	r0, fp	@, g
@ src/game/guide_rules.h:45:     g->menu_screen=source;
	str	r3, [fp, #392]	@ screen, g_44(D)->menu_screen
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	bl	gift_next		@
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	mov	r2, #19	@ tmp1536,
@ src/game/guide_rules.h:46:     g->menu_row=gift_next(g,REGION_COUNT-1,0);
	str	r0, [fp, #388]	@ _342, g_44(D)->menu_row
@ src/game/guide_rules.h:47:     g->phase=GIFTS;
	str	r2, [fp, #4]	@ tmp1536, g_44(D)->phase
@ src/game/guide_rules.h:48: }
	b	.L1382		@
.L2117:
@ src/game/guide_rules.h:120:             else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
	mov	r2, #11	@ tmp1532,
	str	r2, [fp, #4]	@ tmp1532, g_44(D)->phase
@ src/game/guide_rules.h:120:             else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
	str	r3, [fp, #308]	@ screen, g_44(D)->wardrobe_row
@ src/game/guide_rules.h:120:             else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
	mov	r3, #8	@ tmp1534,
	str	r3, [fp, #392]	@ tmp1534, g_44(D)->menu_screen
	b	.L1080		@
.L2116:
@ src/game/guide_rules.h:119:             else if (g->menu_row==2) { g->menu_screen=7; g->save_request=(4u<<8); }
	mov	r3, #7	@ tmp1530,
	str	r3, [fp, #392]	@ tmp1530,
@ src/game/guide_rules.h:119:             else if (g->menu_row==2) { g->menu_screen=7; g->save_request=(4u<<8); }
	mov	r3, #1024	@ tmp1531,
	str	r3, [fp, #396]	@ tmp1531,
	b	.L1080		@
.L1132:
@ src/game/expedition.h:214:             else if(plan_options(g)&(1u<<g->wish))g->challenge_slot=g->wish+1;
	ldr	r3, [fp, #816]	@ _2212, g_44(D)->wish
	b	.L1382		@
.L2142:
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	cmp	r3, #0	@ _276,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	subne	r3, r3, #1	@ _279, _276,
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
@ src/game/campaign.h:199:     if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
	moveq	r3, #12	@ _279,
	b	.L1377		@
.L2093:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _755, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _755, MEM <volatile uint32_t> [(volatile struct GameState *)_89 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1382		@
.L2092:
@ src/game/campaign.h:378:             g->message=MSG_TIRED;
	mov	r3, #3	@ tmp1811,
	str	r3, [fp, #40]	@ tmp1811, g_44(D)->message
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	ldr	r3, [fp, #360]	@ _741, g_44(D)->sound_event
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	add	r3, r3, #256	@ _742, _741,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	bic	r3, r3, #255	@ _743, _742,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	orr	r3, r3, #12	@ _744, _743,
@ src/game/rules.c:108:     g->sound_event=((g->sound_event+256u)&~255u)|cue;
	str	r3, [fp, #360]	@ _744, g_44(D)->sound_event
.L1200:
	add	r3, fp, r2, lsl #2	@ _1552, g, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r1, [r3, #664]	@ _746, MEM <volatile uint32_t> [(volatile struct GameState *)_1552 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r1, #0	@ _746,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	add	r2, r2, #1	@ i, i,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	beq	.L2152		@,
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	cmp	r2, #4	@ i,
	bne	.L1200		@,
	b	.L1382		@
.L2152:
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	ldr	r2, [fp, #360]	@ _747, g_44(D)->sound_event
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	str	r2, [r3, #664]	@ _747, MEM <volatile uint32_t> [(volatile struct GameState *)_1552 + 664B]
@ src/game/rules.c:111:     for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
	b	.L1382		@
.L2126:
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	cmp	r3, #0	@ _868,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	subne	r3, r3, #1	@ _870, _868,
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
@ src/game/guide_rules.h:40:     if (backwards) return old ? old-1 : count-1;
	moveq	r3, #2	@ _870,
	b	.L1278		@
.L2150:
@ src/game/guide_rules.h:239:         if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) {
	tst	r4, #240	@ keys,
	beq	.L1370		@,
@ src/game/guide_rules.h:240:             g->reply^=1u;
	ldr	r3, [fp, #336]	@ _932, g_44(D)->reply
@ src/game/guide_rules.h:240:             g->reply^=1u;
	eor	r3, r3, #1	@ _933, _932,
	str	r3, [fp, #336]	@ _933, g_44(D)->reply
@ src/game/guide_rules.h:241:             g->branch=g->reply;
	ldr	r3, [fp, #336]	@ _934, g_44(D)->reply
@ src/game/guide_rules.h:241:             g->branch=g->reply;
	str	r3, [fp, #340]	@ _934, g_44(D)->branch
	b	.L1382		@
.L1339:
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r3, [fp, #124]	@ _1570, g_44(D)->region
	add	r3, fp, r3, lsl #2	@ _32, g, _1570,
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	ldr	r2, [r3, #1320]	@ _1499, MEM <volatile uint32_t> [(volatile struct GameState *)_32 + 1320B]
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	orr	r2, r2, #1	@ _90, _1499,
@ src/game/expedition.h:109:         if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
	mov	r1, ip	@ _947, s_1096
	ldr	r8, [sp, #12]	@ map, %sfp
	ldr	r4, [sp, #20]	@ keys, %sfp
@ src/game/expedition.h:115:     g->friends[g->region]|=1;
	str	r2, [r3, #1320]	@ _90, MEM <volatile uint32_t> [(volatile struct GameState *)_32 + 1320B]
	b	.L1342		@
	.size	rules_input, .-rules_input
	.section	.rodata.str1.4,"aMS",%progbits,1
	.align	2
.LC5:
	.ascii	"LC\000"
	.align	2
.LC6:
	.ascii	"NT\000"
	.align	2
.LC7:
	.ascii	"VU\000"
	.align	2
.LC8:
	.ascii	"EN\000"
	.align	2
.LC9:
	.ascii	"CR\000"
	.align	2
.LC10:
	.ascii	"FIRST FRAME\000"
	.align	2
.LC11:
	.ascii	"RECORD YOUR FIRST BIRD\000"
	.align	2
.LC12:
	.ascii	"POCKET GUIDE\000"
	.align	2
.LC13:
	.ascii	"RECORD 10 SPECIES\000"
	.align	2
.LC14:
	.ascii	"WIDE LENS\000"
	.align	2
.LC15:
	.ascii	"RECORD 20 SPECIES\000"
	.align	2
.LC16:
	.ascii	"COMPLETE ATLAS\000"
	.align	2
.LC17:
	.ascii	"RECORD ALL 39 SPECIES\000"
	.align	2
.LC18:
	.ascii	"GALLIFORM CLUB\000"
	.align	2
.LC19:
	.ascii	"RECORD ALL 4 GALLIFORMES\000"
	.align	2
.LC20:
	.ascii	"STEADY HAND\000"
	.align	2
.LC21:
	.ascii	"TAKE 10 MISS-FREE PHOTOS\000"
	.align	2
.LC22:
	.ascii	"WING TRACKER\000"
	.align	2
.LC23:
	.ascii	"PHOTOGRAPH 5 FLYING BIRDS\000"
	.align	2
.LC24:
	.ascii	"LOCAL EXPERT\000"
	.align	2
.LC25:
	.ascii	"FIND ALL 9 AT ONE STOP\000"
	.align	2
.LC26:
	.ascii	"TIDELAND SEAL\000"
	.align	2
.LC27:
	.ascii	"QUALIFY THE JIANGSU BOSS\000"
	.align	2
.LC28:
	.ascii	"EVERGREEN SEAL\000"
	.align	2
.LC29:
	.ascii	"QUALIFY THE HUNAN BOSS\000"
	.align	2
.LC30:
	.ascii	"HIGHLAND SEAL\000"
	.align	2
.LC31:
	.ascii	"QUALIFY THE GUIZHOU BOSS\000"
	.align	2
.LC32:
	.ascii	"SNOWLAND SEAL\000"
	.align	2
.LC33:
	.ascii	"QUALIFY THE LIAONING BOSS\000"
	.align	2
.LC34:
	.ascii	"GRAND TOUR\000"
	.align	2
.LC35:
	.ascii	"CLEAR ALL 12 PROVINCES\000"
	.align	2
.LC36:
	.ascii	"STAMP ALBUM\000"
	.align	2
.LC37:
	.ascii	"EARN 3 STAMPS IN ONE TRIP\000"
	.align	2
.LC38:
	.ascii	"GOLDEN WING\000"
	.align	2
.LC39:
	.ascii	"CLEAN GOLD PHOTO IN FLIGHT\000"
	.align	2
.LC40:
	.ascii	"TIDEWALKER\000"
	.align	2
.LC41:
	.ascii	"USE A TIDE PASS TO CROSS\000"
	.align	2
.LC42:
	.ascii	"SEA LEGS\000"
	.align	2
.LC43:
	.ascii	"MARK A BIRD IN ALL 3 WATCHES\000"
	.align	2
.LC44:
	.ascii	"PELAGIC CLUB\000"
	.align	2
.LC45:
	.ascii	"RECORD ALL 9 SEA BIRDS\000"
	.global	birds
	.align	2
.LC46:
	.ascii	"EUROPEAN ROBIN\000"
	.align	2
.LC47:
	.ascii	"ERITHACUS RUBECULA\000"
	.align	2
.LC48:
	.ascii	"OUR SPECIAL RED-BREASTED GUEST\000"
	.align	2
.LC49:
	.ascii	"LIGHT-VENTED BULBUL\000"
	.align	2
.LC50:
	.ascii	"PYCNONOTUS SINENSIS\000"
	.align	2
.LC51:
	.ascii	"WHITE NAPE AMONG GREEN LEAVES\000"
	.align	2
.LC52:
	.ascii	"SPOTTED DOVE\000"
	.align	2
.LC53:
	.ascii	"SPILOPELIA CHINENSIS\000"
	.align	2
.LC54:
	.ascii	"WHITE PEARLS ON A BLACK COLLAR\000"
	.align	2
.LC55:
	.ascii	"SPOT-BILLED DUCK\000"
	.align	2
.LC56:
	.ascii	"ANAS ZONORHYNCHA\000"
	.align	2
.LC57:
	.ascii	"A YELLOW BILL TIP ON THE POND\000"
	.align	2
.LC58:
	.ascii	"LITTLE EGRET\000"
	.align	2
.LC59:
	.ascii	"EGRETTA GARZETTA\000"
	.align	2
.LC60:
	.ascii	"WHITE WINGS AND YELLOW FEET\000"
	.align	2
.LC61:
	.ascii	"NIGHT HERON\000"
	.align	2
.LC62:
	.ascii	"NYCTICORAX NYCTICORAX\000"
	.align	2
.LC63:
	.ascii	"RED EYES IN THE EVENING LIGHT\000"
	.align	2
.LC64:
	.ascii	"BLACK KITE\000"
	.align	2
.LC65:
	.ascii	"MILVUS MIGRANS\000"
	.align	2
.LC66:
	.ascii	"A FORKED TAIL TILTS IN THE UPDRAFT\000"
	.align	2
.LC67:
	.ascii	"CHINESE BLACKBIRD\000"
	.align	2
.LC68:
	.ascii	"TURDUS MANDARINUS\000"
	.align	2
.LC69:
	.ascii	"A GOLDEN BILL ABOVE THE LAWN\000"
	.align	2
.LC70:
	.ascii	"PEREGRINE FALCON\000"
	.align	2
.LC71:
	.ascii	"FALCO PEREGRINUS\000"
	.align	2
.LC72:
	.ascii	"A SLATE BACK AND A BARBED STOOP\000"
	.align	2
.LC73:
	.ascii	"BLACK-THROATED TIT\000"
	.align	2
.LC74:
	.ascii	"AEGITHALOS CONCINNUS\000"
	.align	2
.LC75:
	.ascii	"A RUSTY CAP ABOVE A BLACK BIB\000"
	.align	2
.LC76:
	.ascii	"MANDARIN DUCK\000"
	.align	2
.LC77:
	.ascii	"AIX GALERICULATA\000"
	.align	2
.LC78:
	.ascii	"ORANGE SAILS RISE ON HIS BACK\000"
	.align	2
.LC79:
	.ascii	"RED-BILLED BLUE MAGPIE\000"
	.align	2
.LC80:
	.ascii	"UROCISSA ERYTHRORYNCHA\000"
	.align	2
.LC81:
	.ascii	"A WHITE TIP ON A BLUE STREAMER\000"
	.align	2
.LC82:
	.ascii	"AZURE-WINGED MAGPIE\000"
	.align	2
.LC83:
	.ascii	"CYANOPICA CYANUS\000"
	.align	2
.LC84:
	.ascii	"A BLACK CAP AND SKY BLUE WINGS\000"
	.align	2
.LC85:
	.ascii	"EURASIAN SPOONBILL\000"
	.align	2
.LC86:
	.ascii	"PLATALEA LEUCORODIA\000"
	.align	2
.LC87:
	.ascii	"A FLAT SPOON SWEEPS THE SHALLOWS\000"
	.align	2
.LC88:
	.ascii	"REED PARROTBILL\000"
	.align	2
.LC89:
	.ascii	"PARADOXORNIS HEUDEI\000"
	.align	2
.LC90:
	.ascii	"A DEEP YELLOW BILL AMONG REEDS\000"
	.align	2
.LC91:
	.ascii	"RED-WHISKERED BULBUL\000"
	.align	2
.LC92:
	.ascii	"PYCNONOTUS JOCOSUS\000"
	.align	2
.LC93:
	.ascii	"A RED CHEEK BELOW A SPIKED CREST\000"
	.align	2
.LC94:
	.ascii	"WHITE-THROATED KINGFISHER\000"
	.align	2
.LC95:
	.ascii	"HALCYON SMYRNENSIS\000"
	.align	2
.LC96:
	.ascii	"WHITE BIB AND A DAGGER OF RED\000"
	.align	2
.LC97:
	.ascii	"FORK-TAILED SUNBIRD\000"
	.align	2
.LC98:
	.ascii	"AETHOPYGA CHRISTINAE\000"
	.align	2
.LC99:
	.ascii	"A CURVED BILL PROBES A BLOSSOM\000"
	.align	2
.LC100:
	.ascii	"CRESTED MYNA\000"
	.align	2
.LC101:
	.ascii	"ACRIDOTHERES CRISTATELLUS\000"
	.align	2
.LC102:
	.ascii	"A TUFT CURLS OVER AN IVORY BILL\000"
	.align	2
.LC103:
	.ascii	"PHEASANT-TAILED JACANA\000"
	.align	2
.LC104:
	.ascii	"HYDROPHASIANUS CHIRURGUS\000"
	.align	2
.LC105:
	.ascii	"LONG TOES SPAN THE LILY PADS\000"
	.align	2
.LC106:
	.ascii	"SIBERIAN CRANE\000"
	.align	2
.LC107:
	.ascii	"LEUCOGERANUS LEUCOGERANUS\000"
	.align	2
.LC108:
	.ascii	"RED FACE ABOVE A WHITE BREAST\000"
	.align	2
.LC109:
	.ascii	"RED-BILLED LEIOTHRIX\000"
	.align	2
.LC110:
	.ascii	"LEIOTHRIX LUTEA\000"
	.align	2
.LC111:
	.ascii	"SCARLET AND GOLD EDGE THE WING\000"
	.align	2
.LC112:
	.ascii	"EURASIAN SPARROWHAWK\000"
	.align	2
.LC113:
	.ascii	"ACCIPITER NISUS\000"
	.align	2
.LC114:
	.ascii	"SHORT ROUND WINGS THREAD THE WOOD\000"
	.align	2
.LC115:
	.ascii	"SILVER PHEASANT\000"
	.align	2
.LC116:
	.ascii	"LOPHURA NYCTHEMERA\000"
	.align	2
.LC117:
	.ascii	"FINE BLACK LINES ON A SILVER BACK\000"
	.align	2
.LC118:
	.ascii	"GOLDEN PHEASANT\000"
	.align	2
.LC119:
	.ascii	"CHRYSOLOPHUS PICTUS\000"
	.align	2
.LC120:
	.ascii	"GOLD CREST AND A SCARLET BREAST\000"
	.align	2
.LC121:
	.ascii	"WHITE-TAILED EAGLE\000"
	.align	2
.LC122:
	.ascii	"HALIAEETUS ALBICILLA\000"
	.align	2
.LC123:
	.ascii	"A WHITE WEDGE TRAILS A DARK BODY\000"
	.align	2
.LC124:
	.ascii	"REEVES PHEASANT\000"
	.align	2
.LC125:
	.ascii	"SYRMATICUS REEVESII\000"
	.align	2
.LC126:
	.ascii	"A LONG BARRED TAIL TRAILS BEHIND\000"
	.align	2
.LC127:
	.ascii	"RED-CROWNED CRANE\000"
	.align	2
.LC128:
	.ascii	"GRUS JAPONENSIS\000"
	.align	2
.LC129:
	.ascii	"A RED CROWN ABOVE A BLACK NECK\000"
	.align	2
.LC130:
	.ascii	"HAZEL GROUSE\000"
	.align	2
.LC131:
	.ascii	"TETRASTES BONASIA\000"
	.align	2
.LC132:
	.ascii	"A WHITE RIM AROUND A BLACK BIB\000"
	.align	2
.LC133:
	.ascii	"BLACK-FACED SPOONBILL\000"
	.align	2
.LC134:
	.ascii	"PLATALEA MINOR\000"
	.align	2
.LC135:
	.ascii	"DARK FACE AND A FLAT SPOON BILL\000"
	.align	2
.LC136:
	.ascii	"MASKED BOOBY\000"
	.align	2
.LC137:
	.ascii	"SULA DACTYLATRA\000"
	.align	2
.LC138:
	.ascii	"A BLACK MASK OVER A BLUE-GREY BILL\000"
	.align	2
.LC139:
	.ascii	"BROWN BOOBY\000"
	.align	2
.LC140:
	.ascii	"SULA LEUCOGASTER\000"
	.align	2
.LC141:
	.ascii	"CHOCOLATE WINGS OVER A WHITE BELLY\000"
	.align	2
.LC142:
	.ascii	"RED-FOOTED BOOBY\000"
	.align	2
.LC143:
	.ascii	"SULA SULA\000"
	.align	2
.LC144:
	.ascii	"SCARLET FEET UNDER WHITE PLUMAGE\000"
	.align	2
.LC145:
	.ascii	"SWINHOES STORM PETREL\000"
	.align	2
.LC146:
	.ascii	"HYDROBATES MONORHIS\000"
	.align	2
.LC147:
	.ascii	"SOOTY WINGS AND A SHALLOW FORKED TAIL\000"
	.align	2
.LC148:
	.ascii	"RED-TAILED TROPICBIRD\000"
	.align	2
.LC149:
	.ascii	"PHAETHON RUBRICAUDA\000"
	.align	2
.LC150:
	.ascii	"TWO SCARLET STREAMERS TRAIL THE TAIL\000"
	.align	2
.LC151:
	.ascii	"WHITE-TAILED TROPICBIRD\000"
	.align	2
.LC152:
	.ascii	"PHAETHON LEPTURUS\000"
	.align	2
.LC153:
	.ascii	"A BLACK EYE LINE OVER A GOLDEN BILL\000"
	.align	2
.LC154:
	.ascii	"BONIN PETREL\000"
	.align	2
.LC155:
	.ascii	"PTERODROMA HYPOLEUCA\000"
	.align	2
.LC156:
	.ascii	"A WHITE FOREHEAD ABOVE A DARK M\000"
	.align	2
.LC157:
	.ascii	"STREAKED SHEARWATER\000"
	.align	2
.LC158:
	.ascii	"CALONECTRIS LEUCOMELAS\000"
	.align	2
.LC159:
	.ascii	"PALE STREAKS ON A BROWN SEA BACK\000"
	.align	2
.LC160:
	.ascii	"BULWERS PETREL\000"
	.align	2
.LC161:
	.ascii	"BULWERIA BULWERII\000"
	.align	2
.LC162:
	.ascii	"A PALE BAND CROSSES SOOTY WINGS\000"
	.section	.rodata
	.align	2
	.set	.LANCHOR0,. + 0
	.type	sea_wing_up, %object
	.size	sea_wing_up, 128
sea_wing_up:
	.ascii	" 1           1 \000"
	.ascii	" 11         11 \000"
	.ascii	" 121       121 \000"
	.ascii	"  1221   1221  \000"
	.ascii	"   122212221   \000"
	.ascii	"     12221     \000"
	.ascii	"      121      \000"
	.ascii	"       1       \000"
	.type	pin_maps.3, %object
	.size	pin_maps.3, 4
pin_maps.3:
	.ascii	"\000\003\007\011"
	.type	filter_maps.2, %object
	.size	filter_maps.2, 4
filter_maps.2:
	.ascii	"\002\005\010\012"
	.type	province_map, %object
	.size	province_map, 182
province_map:
@ trail:
	.short	15872
	.short	992
	.short	32
	.short	62
	.short	0
@ guide_x:
	.byte	3
@ guide_y:
	.byte	4
@ post_x:
	.byte	13
@ post_y:
	.byte	1
@ trail:
	.short	16128
	.short	286
	.short	272
	.short	496
	.short	0
@ guide_x:
	.byte	4
@ guide_y:
	.byte	2
@ post_x:
	.byte	13
@ post_y:
	.byte	1
@ trail:
	.short	1984
	.short	1088
	.short	1150
	.short	1024
	.short	15360
@ guide_x:
	.byte	5
@ guide_y:
	.byte	3
@ post_x:
	.byte	13
@ post_y:
	.byte	5
@ trail:
	.short	240
	.short	144
	.short	16272
	.short	30
	.short	0
@ guide_x:
	.byte	6
@ guide_y:
	.byte	1
@ post_x:
	.byte	13
@ post_y:
	.byte	3
@ trail:
	.short	62
	.short	15392
	.short	1056
	.short	1056
	.short	2016
@ guide_x:
	.byte	4
@ guide_y:
	.byte	1
@ post_x:
	.byte	13
@ post_y:
	.byte	2
@ trail:
	.short	16128
	.short	256
	.short	496
	.short	16
	.short	30
@ guide_x:
	.byte	6
@ guide_y:
	.byte	3
@ post_x:
	.byte	13
@ post_y:
	.byte	1
@ trail:
	.short	15360
	.short	1998
	.short	72
	.short	120
	.short	0
@ guide_x:
	.byte	5
@ guide_y:
	.byte	4
@ post_x:
	.byte	13
@ post_y:
	.byte	1
@ trail:
	.short	480
	.short	12576
	.short	4414
	.short	7936
	.short	0
@ guide_x:
	.byte	7
@ guide_y:
	.byte	1
@ post_x:
	.byte	13
@ post_y:
	.byte	2
@ trail:
	.short	14336
	.short	2288
	.short	2192
	.short	2206
	.short	3968
@ guide_x:
	.byte	6
@ guide_y:
	.byte	2
@ post_x:
	.byte	13
@ post_y:
	.byte	1
@ trail:
	.short	14
	.short	15368
	.short	1144
	.short	1088
	.short	1984
@ guide_x:
	.byte	5
@ guide_y:
	.byte	3
@ post_x:
	.byte	13
@ post_y:
	.byte	2
@ trail:
	.short	7680
	.short	4608
	.short	13280
	.short	32
	.short	62
@ guide_x:
	.byte	7
@ guide_y:
	.byte	3
@ post_x:
	.byte	13
@ post_y:
	.byte	3
@ trail:
	.short	3968
	.short	2206
	.short	2192
	.short	14480
	.short	240
@ guide_x:
	.byte	9
@ guide_y:
	.byte	1
@ post_x:
	.byte	13
@ post_y:
	.byte	4
@ trail:
	.short	480
	.short	1008
	.short	4092
	.short	16380
	.short	2040
@ guide_x:
	.byte	6
@ guide_y:
	.byte	3
@ post_x:
	.byte	12
@ post_y:
	.byte	4
	.space	2
	.type	perches, %object
	.size	perches, 78
perches:
	.ascii	"\010\002"
	.ascii	"\005\003"
	.ascii	"\013\001"
	.ascii	"\005\004"
	.ascii	"\010\002"
	.ascii	"\013\001"
	.ascii	"\002\003"
	.ascii	"\007\001"
	.ascii	"\012\004"
	.ascii	"\002\004"
	.ascii	"\012\003"
	.ascii	"\007\003"
	.ascii	"\001\001"
	.ascii	"\012\003"
	.ascii	"\007\005"
	.ascii	"\002\005"
	.ascii	"\010\002"
	.ascii	"\013\001"
	.ascii	"\002\002"
	.ascii	"\010\002"
	.ascii	"\013\001"
	.ascii	"\003\003"
	.ascii	"\012\004"
	.ascii	"\014\002"
	.ascii	"\002\004"
	.ascii	"\010\005"
	.ascii	"\013\002"
	.ascii	"\002\001"
	.ascii	"\010\005"
	.ascii	"\013\002"
	.ascii	"\002\005"
	.ascii	"\011\002"
	.ascii	"\014\001"
	.ascii	"\002\002"
	.ascii	"\006\005"
	.ascii	"\013\003"
	.ascii	"\010\001"
	.ascii	"\004\002"
	.ascii	"\012\005"
	.space	2
	.type	birds, %object
	.size	birds, 936
birds:
@ name:
	.word	.LC46
@ scientific:
	.word	.LC47
@ note:
	.word	.LC48
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	0
@ name:
	.word	.LC49
@ scientific:
	.word	.LC50
@ note:
	.word	.LC51
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	1
@ name:
	.word	.LC52
@ scientific:
	.word	.LC53
@ note:
	.word	.LC54
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC55
@ scientific:
	.word	.LC56
@ note:
	.word	.LC57
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	1
@ name:
	.word	.LC58
@ scientific:
	.word	.LC59
@ note:
	.word	.LC60
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC61
@ scientific:
	.word	.LC62
@ note:
	.word	.LC63
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC64
@ scientific:
	.word	.LC65
@ note:
	.word	.LC66
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	1
@ name:
	.word	.LC67
@ scientific:
	.word	.LC68
@ note:
	.word	.LC69
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	2
@ name:
	.word	.LC70
@ scientific:
	.word	.LC71
@ note:
	.word	.LC72
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	0
@ name:
	.word	.LC73
@ scientific:
	.word	.LC74
@ note:
	.word	.LC75
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	0
@ name:
	.word	.LC76
@ scientific:
	.word	.LC77
@ note:
	.word	.LC78
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC79
@ scientific:
	.word	.LC80
@ note:
	.word	.LC81
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	0
@ name:
	.word	.LC82
@ scientific:
	.word	.LC83
@ note:
	.word	.LC84
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	0
@ name:
	.word	.LC85
@ scientific:
	.word	.LC86
@ note:
	.word	.LC87
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC88
@ scientific:
	.word	.LC89
@ note:
	.word	.LC90
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC91
@ scientific:
	.word	.LC92
@ note:
	.word	.LC93
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	0
@ name:
	.word	.LC94
@ scientific:
	.word	.LC95
@ note:
	.word	.LC96
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC97
@ scientific:
	.word	.LC98
@ note:
	.word	.LC99
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	0
@ name:
	.word	.LC100
@ scientific:
	.word	.LC101
@ note:
	.word	.LC102
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	1
@ name:
	.word	.LC103
@ scientific:
	.word	.LC104
@ note:
	.word	.LC105
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC106
@ scientific:
	.word	.LC107
@ note:
	.word	.LC108
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC109
@ scientific:
	.word	.LC110
@ note:
	.word	.LC111
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	0
@ name:
	.word	.LC112
@ scientific:
	.word	.LC113
@ note:
	.word	.LC114
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	1
@ name:
	.word	.LC115
@ scientific:
	.word	.LC116
@ note:
	.word	.LC117
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC118
@ scientific:
	.word	.LC119
@ note:
	.word	.LC120
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC121
@ scientific:
	.word	.LC122
@ note:
	.word	.LC123
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC124
@ scientific:
	.word	.LC125
@ note:
	.word	.LC126
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	0
@ name:
	.word	.LC127
@ scientific:
	.word	.LC128
@ note:
	.word	.LC129
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC130
@ scientific:
	.word	.LC131
@ note:
	.word	.LC132
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC133
@ scientific:
	.word	.LC134
@ note:
	.word	.LC135
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC136
@ scientific:
	.word	.LC137
@ note:
	.word	.LC138
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	1
@ name:
	.word	.LC139
@ scientific:
	.word	.LC140
@ note:
	.word	.LC141
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	0
@ name:
	.word	.LC142
@ scientific:
	.word	.LC143
@ note:
	.word	.LC144
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	2
@ name:
	.word	.LC145
@ scientific:
	.word	.LC146
@ note:
	.word	.LC147
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC148
@ scientific:
	.word	.LC149
@ note:
	.word	.LC150
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC151
@ scientific:
	.word	.LC152
@ note:
	.word	.LC153
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	0
@ name:
	.word	.LC154
@ scientific:
	.word	.LC155
@ note:
	.word	.LC156
@ cost:
	.word	3
@ points:
	.word	7
@ preferred:
	.word	2
@ name:
	.word	.LC157
@ scientific:
	.word	.LC158
@ note:
	.word	.LC159
@ cost:
	.word	1
@ points:
	.word	2
@ preferred:
	.word	1
@ name:
	.word	.LC160
@ scientific:
	.word	.LC161
@ note:
	.word	.LC162
@ cost:
	.word	2
@ points:
	.word	4
@ preferred:
	.word	2
	.type	visits.20, %object
	.size	visits.20, 117
visits.20:
	.ascii	"\000\001\002\003\004\005\006\007\010"
	.ascii	"\011\026\013\003\012\005\014\007\002"
	.ascii	"\014\001\002\003\015\016\006\004\033"
	.ascii	"\017\001\027\003\020\005\022\007\021"
	.ascii	"\025\026\013\003\023\024\022\007\027"
	.ascii	"\025\026\027\003\012\005\006\007\032"
	.ascii	"\011\026\030\003\012\005\025\007\013"
	.ascii	"\025\026\027\003\020\005\011\007\013"
	.ascii	"\011\026\030\003\004\005\025\007\032"
	.ascii	"\014\026\034\003\012\033\006\015\031"
	.ascii	"\014\026\034\003\012\033\006\015\031"
	.ascii	"\014\026\002\003\015\035\006\004\031"
	.ascii	"%\037\036# !&\"$"
	.space	3
	.type	subjects.8, %object
	.size	subjects.8, 26
subjects.8:
	.ascii	"\000\004"
	.ascii	"\000\004"
	.ascii	"\005\004"
	.ascii	"\000\004"
	.ascii	"\004\005"
	.ascii	"\002\000"
	.ascii	"\002\000"
	.ascii	"\002\004"
	.ascii	"\010\004"
	.ascii	"\005\000"
	.ascii	"\002\005"
	.ascii	"\005\010"
	.ascii	"\000\004"
	.space	2
	.type	slot_habitat.1, %object
	.size	slot_habitat.1, 9
slot_habitat.1:
	.ascii	"\000\000\000\001\001\001\002\002\002"
	.space	3
	.type	slot_index.0, %object
	.size	slot_index.0, 9
slot_index.0:
	.ascii	"\000\001\002\000\001\002\000\001\002"
	.space	3
	.type	ranks.19, %object
	.size	ranks.19, 39
ranks.19:
	.ascii	"\001\001\002\001\002\002\001\001\002\002\003\003\002"
	.ascii	"\003\004\002\003\003\001\003\004\002\003\004\003\004"
	.ascii	"\004\004\003\004\004\003\002\004\004\002\003\001\002"
	.space	1
	.type	status.18, %object
	.size	status.18, 39
status.18:
	.ascii	"\000\000\000\000\000\000\000\000\000\000\000\000\000"
	.ascii	"\000\001\000\000\000\000\000\004\000\000\000\000\000"
	.ascii	"\002\002\000\003\000\000\000\000\000\000\002\001\000"
	.space	1
	.type	text.17, %object
	.size	text.17, 20
text.17:
	.word	.LC5
	.word	.LC6
	.word	.LC7
	.word	.LC8
	.word	.LC9
	.type	subjects.9, %object
	.size	subjects.9, 4
subjects.9:
	.ascii	"\005\002\010\005"
	.type	sea_subjects.16, %object
	.size	sea_subjects.16, 3
sea_subjects.16:
	.ascii	"\000\004\010"
	.space	1
	.type	northern.15, %object
	.size	northern.15, 6
northern.15:
	.ascii	"\000\003\005"
	.ascii	"\004\001\002"
	.space	2
	.type	subjects.14, %object
	.size	subjects.14, 3
subjects.14:
	.ascii	"\004\003\002"
	.space	1
	.type	night.13, %object
	.size	night.13, 16
night.13:
	.ascii	"$&$&$&$&$&$&$&%%"
	.type	offshore.12, %object
	.size	offshore.12, 16
offshore.12:
	.ascii	"%%%%$$$&&&!!\036\037 \""
	.type	inshore.11, %object
	.size	inshore.11, 16
inshore.11:
	.ascii	"%%%%%%%%%%!!!&&\037"
	.type	table.10, %object
	.size	table.10, 16
table.10:
	.ascii	"%%%&&##  \037\036!\"$%&"
	.type	badge_text, %object
	.size	badge_text, 144
badge_text:
	.word	.LC10
	.word	.LC11
	.word	.LC12
	.word	.LC13
	.word	.LC14
	.word	.LC15
	.word	.LC16
	.word	.LC17
	.word	.LC18
	.word	.LC19
	.word	.LC20
	.word	.LC21
	.word	.LC22
	.word	.LC23
	.word	.LC24
	.word	.LC25
	.word	.LC26
	.word	.LC27
	.word	.LC28
	.word	.LC29
	.word	.LC30
	.word	.LC31
	.word	.LC32
	.word	.LC33
	.word	.LC34
	.word	.LC35
	.word	.LC36
	.word	.LC37
	.word	.LC38
	.word	.LC39
	.word	.LC40
	.word	.LC41
	.word	.LC42
	.word	.LC43
	.word	.LC44
	.word	.LC45
	.type	activity.6, %object
	.size	activity.6, 39
activity.6:
	.ascii	"\001\001\002\000\000\000\000\001\003\003\000\003\003"
	.ascii	"\000\001\001\002\003\001\000\002\001\003\000\000\000"
	.ascii	"\000\002\000\000\003\003\002\003\003\003\003\003\003"
	.space	1
	.type	lead.7, %object
	.size	lead.7, 4
lead.7:
	.ascii	"\006\010\012\007"
	.type	table.5, %object
	.size	table.5, 9
table.5:
	.ascii	"\002\001\004\005\007\003\010\000\006"
	.space	3
	.type	sequence.4, %object
	.size	sequence.4, 12
sequence.4:
	.ascii	"@@\200\200 \020 \020\001\001\002\002"
	.global	__aeabi_uidivmod
	.ident	"GCC: (15:14.2.rel1-1) 14.2.1 20241119"
