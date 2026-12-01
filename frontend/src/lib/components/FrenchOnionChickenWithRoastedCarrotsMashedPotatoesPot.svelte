<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { cupPour, lid, stream } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { timer } from './PadThai.svelte';
  import { cube, mash, potatoes } from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const water='#a9ced1';
  const arc=(t:number)=>Math.sin(Math.PI*t);
  function pose(x:number,y:number,scale:number,angle:number,u:number,v:number){
    const a=angle*Math.PI/180;
    return [x+scale*(u*Math.cos(a)-v*Math.sin(a)),y+scale*(u*Math.sin(a)+v*Math.cos(a))];
  }
</script>

{#snippet boil()}
  {@const load=part(p,.035,.28)}
  {@const tip=43*ease(load,0,.24)}
  {@const sx=115-83*ease(load,.81,1)}
  {@const sy=66-40*ease(load,.81,1)}
  {@const pour=part(p,.28,.59)}
  {@const filled=ease(pour,.22,.79)}
  {@const hot=ease(p,.58,.77)}
  {@render burner(160,172,hot)}<SoupVessel fill="#8e7966"/>
  {#if load<1}<g transform="translate({sx} {sy}) rotate({tip}) scale(.59) translate(-69 0)" opacity={1-ease(load,.81,1)}>{@render bowl()}</g>{/if}
  {#each potatoes as d (d.i)}
    {@const at=.18+.49*d.i/(potatoes.length-1)}
    {@const slide=ease(load,at-.14,at)}
    {@const fall=part(load,at,at+.18)}
    {@const start=pose(sx,sy,.59,tip,(51*d.x-69)*(1-slide),8*d.y*(1-slide))}
    {@const xx=160+48*d.x}
    {@const yy=112+9*d.y+hot*Math.sin(27*p+d.i)*1.3}
    <g transform="translate({mix(start[0],xx,fall)} {mix(start[1],yy,fall*fall)}) rotate({d.angle*.32+tip*(1-fall)}) scale({mix(.38,.49,fall)})">{@render cube(d.i,hot>.8?1:0)}</g>
  {/each}
  <ellipse cx="160" cy="112" rx={60*Math.sqrt(filled)} ry={15.4*Math.sqrt(filled)} fill={water} stroke="none" opacity={.75*filled}/>
  {#if p>=.265 && p<.60}<g opacity={ease(p,.265,.29)-ease(p,.57,.60)}>{@render cupPour(pour,189,62,171,111,water,1,.75)}</g>{/if}
  {#if p>=.50 && p<.69}<g opacity={ease(p,.50,.53)-ease(p,.65,.69)}>{@render seasoning(part(p,.50,.65),'salt',135,111,29)}</g>{/if}
  {@render bubbles(p,hot)}<g transform="translate(161 95)">{@render steam(p,hot)}</g>
  {#if hot>0}<g opacity={hot}>{@render timer('12–15 min',part(p,.63,.94))}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const set=ease(p,.015,.15)}
  {@const lift=ease(p,.15,.25)-ease(p,.44,.55)}
  {@const pouring=part(p,.245,.455)}
  {@const angle=42*lift}
  {@const recenter=ease(p,.83,.94)}
  {@const px=mix(mix(160,107,set)+30*lift,160,recenter)}
  {@const py=mix(mix(112,132,set)-66*lift,112,recenter)}
  {@const ps=mix(mix(1,.74,set),1,recenter)}
  {@const back=part(p,.55,.83)}
  {@const raise=ease(back,.01,.23)-ease(back,.80,1)}
  {@const cx=222+162*(1-set)-36*raise+162*recenter}
  {@const cy=130-57*raise}
  {@const cs=.70}
  {@const ca=-43*raise}
  {@const lip=pose(px,py,ps,angle,59,0)}
  {@const colLip=pose(cx,cy,cs,ca,-57,0)}
  {@const waterLeft=1-ease(pouring,.05,.84)}
  <g transform="translate({81+130*(1-set)+120*recenter} 12) scale(.73 .92)" opacity={set*(1-recenter)}>{@render basin()}</g>
  <g transform="translate({cx} {cy}) rotate({ca}) scale({cs})" opacity={set*(1-recenter)}>{@render colander()}</g>
  <g transform="translate({px} {py}) rotate({angle}) scale({ps}) translate(-160 -112)"><SoupVessel fill="#887563"/></g>
  {#if pouring>0 && pouring<1}
    {@const flow=ease(pouring,0,.1)-ease(pouring,.81,.97)}
    {@render stream(lip[0],lip[1],cx-7,cy,water,5.6,flow)}
    {#each [-13,0,13] as dx (dx)}<path d="M{cx+dx} {cy+24}q1 10 -3 20" fill="none" stroke={water} stroke-width="2.3" opacity={flow}/>{/each}
  {/if}
  {#each potatoes as d (d.i)}
    {@const at=.04+.56*d.i/(potatoes.length-1)}
    {@const slide=ease(pouring,at-.12,at+.08)}
    {@const spill=part(pouring,at+.08,at+.31)}
    {@const returnAt=.17+.39*d.i/(potatoes.length-1)}
    {@const gather=ease(back,returnAt-.16,returnAt)}
    {@const drop=part(back,returnAt,returnAt+.23)}
    {@const pot=pose(px,py,ps,angle,mix(48*d.x,59,slide),9*d.y*(1-slide))}
    {@const basket=pose(cx,cy,cs,ca,mix(43*d.x,-57,gather),7*d.y*(1-gather))}
    {@const x=mix(mix(pot[0],basket[0],spill),px+ps*48*d.x,drop)}
    {@const y=mix(mix(pot[1],basket[1],spill*spill),py+ps*9*d.y,drop*drop)}
    <g transform="translate({x} {y}) rotate({d.angle*.32+angle*(1-spill)+ca*spill*(1-drop)}) scale({.49*mix(mix(ps,cs,spill),ps,drop)})">{@render cube(d.i,1)}</g>
  {/each}
  {#if waterLeft>0}<g transform="translate({px} {py}) rotate({angle}) scale({ps})"><ellipse cx={24*(1-waterLeft)} rx={60*Math.sqrt(waterLeft)} ry={15*Math.sqrt(waterLeft)} fill={water} stroke="none" opacity={.75*waterLeft}/></g>{/if}
  {#if p>.44 && back<1}<g transform="translate({colLip[0]+34} {cy-9})">{@render steam(p,.45*(1-back))}</g>{/if}
  {#if p>.89}<g transform="translate(160 {112-89*(1-ease(p,.89,.98))}) scale(.65 .85)" opacity={ease(p,.89,.94)}>{@render lid()}</g>{/if}
{/snippet}

{#snippet blend()}
  {@const opened=ease(p,.01,.11)}
  {@const butterIn=ease(p,.14,.217)}
  {@const creamIn=ease(p,.24,.317)}
  {@const run=5*part(p,.53,.94)}
  {@const k=Math.min(4,Math.floor(run))}
  {@const f=run-k}
  {@const down=ease(f,.08,.51)-ease(f,.59,.9)}
  {@const mx=(n:number)=>[125,178,143,194,158][n]}
  {@render burner(160,172,.36*opened)}<SoupVessel fill="#9a8060"/>
  {#each potatoes as d (d.i)}
    {@const x=160+48*d.x}
    {@const station=x<138?0:x>181?3:x<151?2:x>165?1:4}
    {@const pressed=ease(run-station,.42,.67)}
    <g transform="translate({x} {112+d.y*8})">
      {#if pressed<1}<g transform="scale(.49 {.49*(1-.82*pressed)})" opacity={1-pressed}>{@render cube(d.i,1)}</g>{/if}
      {#if pressed>0}<ellipse rx={8.6*pressed} ry={3.5*pressed} fill="#ecce91" stroke="#d7b783" stroke-width="1"/>{/if}
    </g>
  {/each}
  {#each [0,1] as i (i)}
    {@const t=i?creamIn:butterIn}
    {@const start=i?.206:.104}
    {#if p>start && run<3.8}
      {@const x=mix(i?188:117,i?180:139,t)}
      {@const y=mix(i?64:70,111,t*t)}
      <g transform="translate({x} {y}) scale({.63*(1-ease(run,i?1.4:2.4,i?2.3:3.3))})" opacity={ease(p,start,start+.02)}>
        {#if !i}{@render butter()}{:else}<path d="M-23 4Q-24 -2 -17 -5Q-11 -7 -8 -13Q-5 -7 4 -8Q12 -7 15 -2Q25 -2 22 5Q17 10 -1 9Q-19 10 -23 4Z" fill="#fff6dd" stroke="#bdae90" stroke-width="1.7"/><path d="M-13 2q9 -5 16 -4" fill="none" stroke="#e1d6b7"/>{/if}
      </g>
    {/if}
    {#if p>=start && p<start+.126}<g transform="translate({(i?188:117)+12*ease(p,start+.081,start+.12)} {(i?64:70)+4-24*ease(p,start+.081,start+.12)}) rotate({-28*t}) scale(.69)" opacity={ease(p,start,start+.015)-ease(p,start+.088,start+.126)}>{@render spoon()}</g>{/if}
  {/each}
  {#if p>.31 && p<.45}<g opacity={ease(p,.31,.324)-ease(p,.415,.45)}>{@render seasoning(part(p,.314,.423),'salt',130,113,22)}</g>{/if}
  {#if p>.365 && p<.5}<g opacity={ease(p,.365,.382)-ease(p,.467,.5)}>{@render seasoning(part(p,.368,.477),'pepper',177,110,24)}</g>{/if}
  {#if p>.435 && p<.586}<g opacity={ease(p,.435,.451)-ease(p,.555,.586)}>{@render cupPour(part(p,.441,.569),193,71,169,112,'#f8f2d9',.48,.55)}</g>{/if}
  <g transform="translate(160 110) scale(1.42 .77)" opacity={ease(run,2.4,4.7)}>{@render mash()}</g>
  {#if p>.515}<g transform="translate({mix(mx(k),mx(Math.min(4,k+1)),ease(f,.73,1))} {87+26*down-25*ease(p,.94,.99)}) scale(.94)" opacity={ease(p,.515,.54)-ease(p,.94,.99)}>{@render masher()}</g>{/if}
  <g transform="translate(163 96)">{@render steam(p,.36*opened)}</g>
  {#if opened<1}<g transform="translate({160+21*opened} {112-89*opened}) scale(.65 .85)" opacity={1-opened}>{@render lid()}</g>{/if}
{/snippet}
{#if step===8}{@render boil()}{:else if step===9}{@render drain()}{:else if step===19}{@render blend()}{/if}
