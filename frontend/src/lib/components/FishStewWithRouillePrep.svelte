<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { burner, fork, stream } from './CarbonaraFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { board, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato, plate, bubbles, steam } from './PierogiFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fennel, aromatic } from './FishStewWithRouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bands=[-36,-18,0,18,36], lanes=[-18,-6,6,18], onionCols=[119,132,146,159,173,184];
  const chunks=[[-39,-3],[-13,-7],[15,-7],[41,-3],[-38,5],[-11,6],[17,5],[42,4]];
  const potatoDish={x:148,y:81,r:67,s:.81}, water='#abcbd0';
  const ends=[-32,-21,-10,0,10,21,32];
</script>

{#snippet blade(x:number,y:number,angle:number,size:number)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>{/snippet}
{#snippet mince(isFennel:boolean,t:number)}
  {@const scale=isFennel?1.00:.74}
  {@const tx=isFennel?82:235}
  {@const time=5*part(t,.23,.93)}
  {@const n=Math.min(4,Math.floor(time))}
  {@const f=time-n}
  {@const k=isFennel?'f':'g'}
  <g transform="translate({tx} 125) scale({scale})">
    <defs><g id="{id}-{k}">
      {#if isFennel}{@render fennel()}{:else}<g transform="scale(1.22 1)">{@render whole('garlic')}</g>{/if}
      {#each [-10,5] as y,r (y)}
        {@const scored=ease(2*part(t,.025,.20)-r,.05,.79)}
        {#if scored>0}<path d="M21 {y}h-41" pathLength="1" stroke-dasharray="{scored} 2" stroke={isFennel?'#859466':'#b59a78'} fill="none" stroke-width="1.6"/>{/if}
      {/each}
    </g></defs>
    {#each ends.slice(1) as right,c (right)}
      {@const left=ends[c]}
      {@const mid=(left+right)/2}
      {@const contact=Math.min(4,c)+.60}
      {@const free=ease(time,contact,contact+.25)}
      <clipPath id="{id}-{k}-{c}"><rect x={left} y="-63" width={right-left} height="92"/></clipPath>
      {#if time<contact}<use href="#{id}-{k}" clip-path="url(#{id}-{k}-{c})"/>
      {:else}{#each [-1,0,1] as r (r)}
        <g transform="translate({mid+(c-2.5)*2*free} {r*(6+4*free)+(c%2?2:-2)*free}) rotate({(c*13+r*21)*free})">
          {#if isFennel}{@render aromatic(0,0,0)}{:else}<path d="M-4 -.6l2 -3.1 4.7 1.1 1 3.3 -3.7 2.4 -3.6 -1.2Z" fill="#fcf0cf" stroke="#9e815c" stroke-width="1.3"/>{/if}
        </g>
      {/each}{/if}
    {/each}
    {#if t>0 && t<.24}
      {@const slit=part(t,.025,.20)*2}
      {@const pass=Math.min(1,Math.floor(slit))}
      {@const run=slit-pass}
      <g opacity={ease(t,0,.02)-ease(t,.20,.24)}>{@render blade(26-51*ease(run,.05,.79),-10+15*pass-9*(1-ease(run,0,.08)+ease(run,.79,.99)),0,.47)}</g>
    {:else if t>=.24 && t<.99}
      {@const down=part(f,.08,.60)-ease(f,.63,.85)}
      <g opacity={1-ease(t,.93,.99)}>{@render blade(mix(ends[n+1],ends[Math.min(5,n+2)],ease(f,.85,1)),-38+61*down,-92,.47)}</g>
    {/if}
  </g>
{/snippet}

{#if step===7}
  {@const o=part(p,.33,.70)}
  {@render board()}{@render mince(true,part(p,0,.33))}
  <g transform="translate(161 124) scale(.86) translate(-148 -118)">
    {#if o===0}{@render peeledOnion()}
    {:else if o<.94}<g class="onion"><OnionPrep action="dice" progress={o/.94}/></g>
    {:else}{#each onionCols as x,c (x)}{#each [0,1,2,3,4,5] as b (b)}
      {@const spread=ease(o,.94,1)}
      <g transform="translate({mix(x-15+3*(b%2),108+c*13+(b%2)*5.8,spread)} {mix(123+Math.floor(b/2)*8+(b%2?7:-2),109+Math.floor(b/2)*13+(b%2)*6,spread)}) rotate({b%2?18:-12}) scale({1-.26*spread})">{@render onionDie()}</g>
    {/each}{/each}{/if}
  </g>
  {@render mince(false,part(p,.70,1))}
{:else if step===9}
  {@const strokes=4*part(p,.045,.93)}
  {@const n=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const pass=ease(f,.04,.68)}
  {@const back=ease(f,.72,.98)}
  {@render board()}
  <g transform="translate(145 120) scale(1.59)">
    {@render potato()}
    <mask id="{id}-skin" maskUnits="userSpaceOnUse" x="-38" y="-28" width="77" height="56"><rect x="-38" y="-28" width="77" height="56" fill="white" stroke="none"/>
      {#each lanes as y,r (y)}<rect x="-38" y={y-6.1} width={77*ease(strokes-r,.04,.68)} height="12.2" fill="black" stroke="none"/>{/each}
    </mask><g mask="url(#{id}-skin)">{@render potato(true)}</g>
    {#each lanes as y,r (y)}
      {@const strip=ease(strokes-r,.04,.68)}
      {@const fall=ease(strokes-r,.69,.97)}
      {#if strip>0}<path d="M0 0 q-5 7 -12 3 t-14 3" transform="translate({mix(-37+74*strip,52+r*2,fall)} {mix(y,1+7*r,fall)}) rotate({24*fall})" fill="none" stroke="#a8794e" stroke-width="3.4" pathLength="1" stroke-dasharray="{strip} 2"/>{/if}
    {/each}
    {#if p<1}<g transform="translate({mix(-37+74*pass,n===3?59:-37,back)} {mix(lanes[n],lanes[Math.min(n+1,3)],back)-12*Math.sin(Math.PI*back)}) rotate(76) translate(-2 -3)" opacity={1-ease(p,.93,1)}>{@render peeler()}</g>{/if}
  </g>
{:else if step===10}
  {@const slit=ease(p,.06,.24)}
  {@const split=ease(p,.24,.31)}
  {@const time=3*part(p,.32,.94)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@render board()}<g transform="translate(149 116) scale(1.60)">
    <defs><g id="{id}-peeled">{@render potato()}</g></defs>
    {#each [-1,1] as side (side)}{#each bands.slice(1) as right,c (right)}
      {@const mid=(right+bands[c])/2}
      {@const release=side<0?.42:.66}
      {@const free=ease(time,Math.min(c,2)+release,Math.min(c,2)+release+.20)}
      <clipPath id="{id}-{c}-{side}"><rect x={bands[c]} y={side<0?-26:0} width={right-bands[c]} height="26"/></clipPath>
      <g transform="translate({(c-1.5)*9*free} {side*(2.5*split+5*free)})">
        {#if time<Math.min(c,2)+release}<use href="#{id}-peeled" clip-path="url(#{id}-{c}-{side})"/>
        {:else}<g transform="translate({mid} {side*9}) rotate({(c*4-7)*side}) scale({c===0||c===3?.66:.80})">{@render potatoCube()}</g>{/if}
      </g>
    {/each}{/each}
    {#if p<.32}<g opacity={1-ease(p,.25,.32)}>{@render blade(35-70*slit,-16*(1-ease(p,0,.06)+ease(p,.25,.32)),0,.49)}</g>
    {:else if p<1}<g opacity={1-ease(p,.94,1)}>{@render blade(mix(bands[n+1],bands[Math.min(3,n+2)],ease(f,.86,1)),-24+51*(part(f,.07,.66)-ease(f,.70,.86)),-91,.34)}</g>{/if}
  </g>
{:else if step===11}
  {@const load=part(p,.02,.40)}
  {@const hot=ease(p,.40,.65)}
  {@const probe=ease(p,.84,.91)-ease(p,.94,1)}
  {@render burner(151,173,hot*.78)}
  <g transform="translate(151 115)">{@render saucepan(id,1,water)}</g>
  {#if load<1}<g transform={tipped(load,potatoDish)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {#each chunks as xy,i (xy)}
    {@const pos=transfer(load,potatoDish,xy[0],xy[1]*1.3,151+xy[0],115+xy[1],i)}
    <g transform="translate({pos.x} {pos.y+hot*Math.sin(30*p+i)*1.1}) rotate({pos.turn+i%3*5}) scale(.59)">{@render potatoCube(hot)}</g>
  {/each}
  <g transform="translate(151 115)">
    <ellipse rx="59.5" ry="14.8" fill={water} stroke="none" opacity={.26*ease(load,.48,.89)}/>
    <g transform="translate(-160 -112)">{@render bubbles(p,hot)}</g>
    <g transform="translate(0 -15)">{@render steam(p,hot)}</g>
  </g>
  <g opacity={ease(p,.58,.67)}>{@render clock(247,58,'5 min',part(p,.63,.95))}</g>
  {#if probe>0}<g transform="translate({168+12*(1-probe)} {118-33*(1-probe)}) scale(.78)" opacity={Math.min(1,probe*4)}>{@render fork()}</g>{/if}
{:else if step===12}
  {@const lift=ease(p,.025,.23)}
  {@const tilt=-22*(ease(p,.20,.34)-ease(p,.72,.83))}
  {@const drain=ease(p,.32,.72)}
  {@const out=ease(p,.72,.88)}
  {@const hoist=ease(p,.83,.96)}
  {@const px=mix(87,158,lift)+12*out}
  {@const py=mix(115,82,lift)-8*out}
  {@const sz=1-.33*lift}
  {@const bx=141}
  {@const by=123-11*hoist}
  {@const angle=tilt*Math.PI/180}
  <g opacity={lift}>{@render basin()}</g>
  <g transform="translate({bx} {by}) scale(.94 .87)" opacity={lift}>{@render colander()}</g>
  <g transform="translate({px} {py}) rotate({tilt}) scale({sz}) translate(64 0)" opacity={1-out}>{@render saucepan(id,1-drain,water,1)}</g>
  {@render stream('M158 82 Q146 89 143 122',.30,.73,p,water,6.6)}
  {#each chunks as xy,i (xy)}
    {@const at=.37+i*.030}
    {@const slide=1-ease(p,at-.123,at)}
    {@const fall=part(p,at,at+.124)}
    {@const dx=(64+xy[0])*sz*slide}
    {@const dy=xy[1]*sz*slide}
    <g transform="translate({mix(px+dx*Math.cos(angle)-dy*Math.sin(angle),bx+xy[0]*.91,fall)} {mix(py+dx*Math.sin(angle)+dy*Math.cos(angle),by+xy[1]*.83,fall*fall)}) rotate({tilt*(1-fall)+i%3*5+13*fall}) scale({.59*mix(sz,.96,fall)})">{@render potatoCube(1)}</g>
  {/each}
  {#each [-27,-12,4,19,30] as dx,i (dx)}
    {@const wave=(p*8+i*.23)%1}
    <path d="M0 -3q-3 4 -.6 5q3 .4 .6 -5Z" transform="translate({bx+dx} {by+32+16*wave})" fill={water} stroke="none" opacity={(ease(p,.35,.40)-ease(p,.76,.92))*Math.sin(Math.PI*wave)}/>
  {/each}
  <g transform="translate({mix(151,bx,drain)} {mix(97,by-17,drain)})">{@render steam(p,.50)}</g>
{:else if step===13}
  {@const peel=ease(p,.15,.65)}
  {@const set=ease(p,.66,.92)}
  {@const x=118+69*peel}
  {@const y=117-9*Math.sin(Math.PI*peel)}
  {@render board()}
  <path d="M110 119Q108 94 128 83Q140 76 151 81Q161 78 175 85Q197 96 192 123Q189 145 171 154Q147 164 129 151Q111 142 110 119Z" fill="#ee9635" stroke="#ba762f"/>
  <path d="M126 95q7 -8 16 -8 M146 80q8 6 13 0" fill="none" stroke="#ffc474" stroke-width="3"/>
  <g fill="#d08233" stroke="none">{#each [[125,104],[121,128],[134,143],[155,151],[165,137],[177,130],[182,101],[174,94],[148,100]] as v (v)}<circle cx={v[0]} cy={v[1]} r="1.3"/>{/each}</g>
  <path d="M118 117Q151 98 187 117" stroke="#fbe1a2" fill="none" stroke-width="7" pathLength="1" stroke-dasharray="{peel} 2"/>
  {#if peel>0}<g transform="translate({mix(x,226,set)} {mix(y,142,set)-15*Math.sin(Math.PI*set)}) rotate({18*set})"><path d="M0 0q-8 9 -15 5q-11 -7 -18 -2t-22 4" fill="none" stroke="#bc772e" stroke-width="8" pathLength="1" stroke-dasharray="{peel} 2"/><path d="M0 -1q-8 9 -15 5q-11 -7 -18 -2t-22 4" fill="none" stroke="#efa33e" stroke-width="5.6" pathLength="1" stroke-dasharray="{peel} 2"/></g>{/if}
  <g transform="translate({mix(x,226,set)} {mix(y,140,set)-15*Math.sin(Math.PI*set)-27*(1-ease(p,0,.14)+ease(p,.91,.99))}) rotate(62) translate(-2 -3)" opacity={1-ease(p,.91,.99)}>{@render peeler()}</g>
{/if}
<style>.onion :global(> path), .onion :global(> ellipse) {display:none}</style>
