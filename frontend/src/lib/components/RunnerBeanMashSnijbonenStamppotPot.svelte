<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { timer } from './PadThai.svelte';
  import { piece } from './BelgianStoempFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { beans, potatoes, strip, mound } from './RunnerBeanMashSnijbonenStamppotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const water='#aad0d1';
  const zones=[-36,0,36];
  const zone=(x:number)=>x<-.29?0:x>.29?2:1;
  function point(x:number,y:number,dx:number,dy:number,s:number,angle:number){
    const a=angle*Math.PI/180;
    return [x+s*(dx*Math.cos(a)-dy*Math.sin(a)),y+s*(dx*Math.sin(a)+dy*Math.cos(a))];
  }
</script>

{#snippet food(root:boolean,i:number)}
  {#if root}<g transform="scale(.86)">{@render piece(i)}</g>{:else}<g transform="scale(.73)">{@render strip(i)}</g>{/if}
{/snippet}
{#snippet boil(root:boolean,background=false)}
  {@const heat=background?1:ease(p,.12,.52)}
  {@const batch=root?potatoes:beans}
  {@const tested=potatoes[6]}
  {@const touch=root?ease(p,.71,.79)-ease(p,.90,.98):0}
  {@const lift=8*(ease(p,.79,.85)-ease(p,.87,.92))}
  {@render burner(160,172,.48+.41*heat)}<SoupVessel fill={water}/>
  {#each batch as s (s.i)}
    <g transform="translate({160+48*s.x} {111+10*s.y+heat*Math.sin(16*p+s.i)*.95-(root && s.i===tested.i?lift:0)}) rotate({s.angle*.73})" opacity={.78-.05*heat}>
      {@render food(root,s.i)}
    </g>
  {/each}
  <ellipse cx="160" cy="112" rx="60" ry="15.1" fill={water} fill-opacity=".19" stroke="none"/>
  {@render bubbles(p,heat)}<g transform="translate(161 94)">{@render steam(p,heat*.85)}</g>
  {#if !background}
    <g opacity={1-ease(p,.22,.35)}>{@render seasoning(part(p,0,.26),'salt',158,111,34)}</g>
    <g opacity={ease(p,.17,.28)}>{@render timer(root?'15–20 min':'10 min',part(p,.22,.87))}</g>
  {/if}
  {#if root && p>.64 && p<.99}
    {@const enter=ease(p,.65,.71)}
    <g transform="translate({160+48*tested.x+11*(1-enter)} {111+10*tested.y-29+28*touch-lift-23*(1-enter)}) scale(.83)" opacity={enter-ease(p,.92,.99)}>{@render fork()}</g>
  {/if}
{/snippet}

{#snippet drain(root:boolean)}
  {@const batch=root?potatoes:beans}
  {@const setup=ease(p,.01,.20)}
  {@const empty=ease(p,.26,.56)}
  {@const park=ease(p,.57,.72)}
  {@const aside=root?0:ease(p,.74,.96)}
  {@const up=root?ease(p,.67,.78):0}
  {@const depart=root?ease(p,.93,1):0}
  {@const lx=mix(221,153,setup)+68*park}
  {@const ly=mix(112,67,setup)+45*park}
  {@const ps=mix(1,.76,setup)+.24*park}
  {@const pa=34*(ease(p,.13,.29)-ease(p,.54,.67))}
  {@const bx=215+30*(1-setup)-55*aside-32*up+32*depart}
  {@const by=123-45*up-13*aside}
  {@const ba=-42*(root?ease(p,.74,.83):0)}
  {@const bs=.77+.20*aside}
  {@const lip=point(bx,by,-60,0,bs,ba)}
  {@const head=part(p,.245,.313)}
  {@const tail=part(p,.505,.591)}
  <g opacity={setup*(1-(root?park:aside))}>{@render basin()}</g>
  <g transform="translate({lx-(root?0:279)*park} {ly}) rotate({pa}) scale({ps}) translate(-221 -112)">
    <SoupVessel/>
    {#if empty<1}<ellipse cx={160+48*empty} cy="112" rx={60*(1-empty)} ry={15*(1-empty)} fill={water} stroke="none"/>{/if}
  </g>
  <g transform="translate({bx} {by}) rotate({ba}) scale({bs})" opacity={setup*(1-depart)}>{@render colander()}</g>
  {#if head>tail}<path d="M{lx} {ly} Q{lx+29} {ly+5} 206 123" fill="none" stroke="#9dcdd5" stroke-width="6.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {#each batch as s,j (s.i)}
    {@const at=.27+.17*j/batch.length}
    {@const slide=1-ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.115)}
    {@const next=.79+.073*j/batch.length}
    {@const slip=root?1-ease(p,next-.075,next):1}
    {@const back=root?part(p,next,next+.08):0}
    {@const src=point(lx,ly,(-61+48*s.x)*slide,(-1+10*s.y)*slide,ps,pa)}
    {@const dst=point(lip[0],lip[1],(60+46*s.x)*slip,8*s.y*slip,bs,ba)}
    <g transform="translate({mix(mix(src[0],dst[0],drop),160+48*s.x,back)} {mix(mix(src[1],dst[1],drop*drop),111+10*s.y,back*back)}) rotate({s.angle*.73+pa*(1-drop)+ba*drop*(1-back)}) scale({mix(mix(ps,bs,drop),1,back)})">{@render food(root,s.i)}</g>
  {/each}
  {#each [-21,-7,7,21] as dx,i (dx)}
    {@const f=(p*8+i*.23)%1}
    <ellipse cx={bx+dx} cy={by+32+18*f} rx="1.5" ry="2.7" fill="#a2cbd3" stroke="none" opacity={(ease(p,.29,.39)-ease(p,.58,.67))*Math.sin(Math.PI*f)}/>
  {/each}
  <g transform="translate({root?mix(211,160,up):bx} {root?95:by-16})">{@render steam(p,ease(p,.29,.51)*(1-.66*ease(p,.66,.97)))}</g>
{/snippet}

{#snippet mashPotatoes()}
  {@const drop=ease(p,.10,.20)}
  {@const out=ease(p,.18,.28)}
  {@const stroke=3*part(p,.25,.89)}
  {@const n=Math.min(2,Math.floor(stroke))}
  {@const f=stroke-n}
  {@const press=ease(f,.06,.47)-ease(f,.55,.83)}
  {@const leave=ease(p,.89,.98)}
  {@const cream=ease(p,.82,.96)}
  <SoupVessel/>
  {#each potatoes as s (s.i)}
    {@const crushed=ease(stroke-zone(s.x),.39,.54)}
    {#if crushed<1}<g transform="translate({160+48*s.x} {111+10*s.y}) rotate({s.angle*.73}) scale(1 {1-.59*crushed})" opacity={1-crushed}>{@render food(true,s.i)}</g>{/if}
  {/each}
  {#each zones as x,i (x)}
    {@const crushed=ease(stroke-i,.39,.61)}
    {#if crushed>0}<g transform="translate({160+x} 111) scale({.76*crushed} {.71*crushed})" opacity={1-cream}>{@render mound(0)}</g>{/if}
  {/each}
  {#if cream>0}<g transform="translate(160 111) scale(1.71 .97)" opacity={cream}>{@render mound(0)}</g>{/if}
  {#if out<1}<g transform="translate({128-40*out} {68-23*out}) rotate({48*ease(p,.02,.13)}) scale(.85)" opacity={1-out}>{@render spoon()}</g>{/if}
  {@const melt=ease(stroke,.38,.72)}
  {#if melt<1}<g transform="translate({mix(126,125,drop)} {mix(65,111,drop)}) rotate({18*drop}) scale({.7*(1-melt)})">{@render butter()}</g>{/if}
  {#each [.29,.62] as start (start)}
    {@const pour=part(p,start,start+.18)}
    {#if pour>0 && pour<1}
      <ellipse cx="183" cy="112" rx={18*ease(pour,.24,.63)} ry={4.5*ease(pour,.24,.63)} fill="#fff4da" stroke="none" opacity={1-ease(pour,.67,1)}/>
      {@render cupPour(pour,188,112,'#fff4da',.26,55)}
    {/if}
  {/each}
  {#if p>=.207 && leave<1}<g transform="translate({160+mix(zones[n],zones[Math.min(n+1,2)],ease(f,.81,1))+26*leave} {78+34*press-20*leave})" opacity={ease(p,.207,.251)-leave}>{@render masher()}</g>{/if}
  <g transform="translate(150 93)">{@render steam(p,.32)}</g>
{/snippet}

{#if step===4 || step===7}{@render boil(step===7)}
{:else if step===5}{@render boil(false,true)}
{:else if step===8 || step===14}{@render drain(step===14)}
{:else if step===15}{@render mashPotatoes()}{/if}
