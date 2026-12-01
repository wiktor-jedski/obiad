<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import PierogiFilling from './PierogiFilling.svelte';
  import { board, bowl, sieve, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { potato, steam, bubbles } from './PierogiFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { crown, head, riced, potSites, stems } from './PotatoCauliflowerAndBroccoliCutletsFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const tubers=[[-31,-2,-12],[10,-5,13],[-5,7,9],[33,6,-14]];
  const drips=[-35,-14,5,21,34];
  const holes=[-16,-11,-6,-1,4,9,14];
  const heads=[94,226];
  const potatoes = (i:number) => i===1 ? .57 : .49;
</script>

{#snippet runoff(x:number,y:number,t:number,strength:number)}
  {#each drips as d,i (d)}
    {@const f=(t*5+i*.23)%1}
    <path d="M0 -3 q-3 4 -.6 5 q3 .5 .6 -5Z" transform="translate({x+d} {y+19*f})" fill="#9ccdd3" stroke="#6fa5ae" stroke-width=".6" opacity={strength*Math.sin(Math.PI*f)}/>
  {/each}
{/snippet}

{#snippet rinse(veg:boolean)}
  {@const sweep=ease(p,.12,.76)}
  {@const x=veg?mix(113,200,sweep):mix(120,196,sweep)}
  {@const water=ease(p,.045,.12)-ease(p,.79,.87)}
  {@render basin()}
  <g transform="translate(158 128) scale(1.22 .91)">{@render colander()}</g>
  {#if veg}
    {#each [123,195] as cx,i (cx)}
      {@const wet=ease(p,i?.55:.12,i?.72:.3)}
      <g transform="translate({cx} {117+2*i}) rotate({(i?8:-9)+2*Math.sin(sweep*Math.PI*4)}) scale(.94)">
        {@render head(i===1)}
        <path d="M-22 -13 q3 -3 5 -2 m16 -7 4 -.5 m14 6 3.5 -1" stroke="#d7edf0" fill="none" opacity={wet} stroke-width="2.2"/>
      </g>
    {/each}
  {:else}
    {#each tubers as d,i (d)}
      {@const wet=ease(x,145+d[0],162+d[0])}
      <g transform="translate({158+d[0]*1.18} {119+d[1]}) rotate({d[2]+sweep*(i%2?7:-9)}) scale({potatoes(i)*1.32})">
        {@render potato(true)}
        <path d="M-18 -9 q4 -4 9 -3 m14 13 4 -2 m-18 7 3 -2" fill="none" stroke="#79623f" stroke-width="3.8" opacity={1-wet}/>
        <path d="M-17 -11 q4 -3 8 -3 m21 9 2 -1" stroke="#eae5c3" stroke-width="2.4" fill="none" opacity={wet}/>
      </g>
    {/each}
  {/if}
  {@render shower(x,42,veg?50:60,water)}
  {@render runoff(158,161,p,ease(p,.11,.21)-ease(p,.84,.97))}
{/snippet}

{#snippet boilPotatoes()}
  {@const hot=ease(p,.12,.48)}
  {@const lift=ease(p,.49,.65)-ease(p,.88,.99)}
  {@const test=ease(p,.67,.78)-ease(p,.82,.90)}
  {@const take=ease(p,.39,.49)-ease(p,.90,.995)}
  {@const cx=170+9*lift}
  {@const cy=107-32*lift}
  {@render burner(160,172,.46+.5*hot)}<SoupVessel fill="#9fc5c8"/>
  {#each tubers as d,i (d)}
    {#if i!==1}<g transform="translate({160+d[0]} {112+d[1]+1.2*hot*Math.sin(20*p+i)}) rotate({d[2]}) scale({potatoes(i)})">{@render potato(true)}</g>{/if}
  {/each}
  <g transform="translate({cx-20*(1-take)} {cy+9-25*(1-take)}) scale(-.84 .84)" opacity={take}>{@render spoon()}</g>
  <g transform="translate({cx} {cy}) rotate(13) scale(.57)">{@render potato(true)}</g>
  <ellipse cx="160" cy="112" rx="60" ry="15.4" fill="#bbdedb" fill-opacity=".25" stroke="none"/>
  {@render bubbles(p,hot)}<g transform="translate(139 93)">{@render steam(p,hot*.76)}</g>
  <g opacity={1-ease(p,.19,.35)}>{@render seasoning(part(p,0,.24),'salt',146,113,36)}</g>
  {#if p>.58 && p<.94}
    <g opacity={ease(p,.58,.67)-ease(p,.86,.94)}>
      <ChefKnife transform="translate({cx+29-28*test} {cy-31+32*test}) rotate(-52) scale(.58) translate(48 22)"/>
    </g>
  {/if}
{/snippet}

{#snippet drain(veg:boolean)}
  {@const lift=ease(p,.015,.28)}
  {@const tip=ease(p,.18,.43)}
  {@const gone=ease(p,.65,.82)}
  {@const shake=(veg?4:1)*Math.sin(part(p,.49,.87)*Math.PI*5)*Math.sin(part(p,.49,.87)*Math.PI)}
  {@const lipX=mix(221,177,lift)}
  {@const lipY=mix(112,82,lift)}
  {@const size=mix(1,.79,lift)}
  {@const angle=tip*35}
  {@const radians=angle*Math.PI/180}
  {@const slots=veg?potSites:tubers}
  <g opacity={lift}>{@render basin()}</g>
  <g transform="translate({224+shake+100*(1-lift)} 124) scale(.79)" opacity={lift}>{@render sieve()}</g>
  {#if p<.72}
    {@const stream=part(p,.28,.35)-part(p,.59,.72)}
    <path d="M{lipX} {lipY} Q{lipX+18} {lipY+6} 213 123" fill="none" stroke="#8abec7" stroke-width="6.4" pathLength="1" stroke-dasharray="{stream} 2" stroke-dashoffset={-part(p,.59,.72)}/>
  {/if}
  <g transform="translate({lipX-95*gone} {lipY}) rotate({angle}) scale({size}) translate(-221 -112)" opacity={1-gone}>
    <SoupVessel fill={p<.65?'#a1c9ca':'#9b806f'}/>
  </g>
  {#each slots as d,i (d)}
    {@const at=.31+i*.041}
    {@const slide=1-ease(p,at-.14,at)}
    {@const fall=part(p,at,at+.19)}
    {@const dx=(-61+d[0])*size*slide}
    {@const dy=d[1]*size*slide}
    {@const x=mix(lipX+dx*Math.cos(radians)-dy*Math.sin(radians),224+shake+d[0]*.89,fall)}
    {@const y=mix(lipY+dx*Math.sin(radians)+dy*Math.cos(radians),122+d[1]*.85,fall*fall)}
    <g transform="translate({x} {y}) rotate({d[2]+angle*(1-fall)}) scale({(veg?.68:potatoes(i))*mix(size,1,fall)})">
      {#if veg}{@render crown(i>=3)}{:else}{@render potato(true)}{/if}
    </g>
  {/each}
  {@render runoff(224+shake,153,p,ease(p,.35,.47)-ease(p,.75,.93))}
  <g transform="translate(223 98)">{@render steam(p,ease(p,.39,.56)*(1-(veg?.7:.84)*ease(p,.74,.98)))}</g>
{/snippet}

{#snippet press()}
  {@const ticks=2*part(p,.015,.76)}
  {@const n=Math.min(1,Math.floor(ticks))}
  {@const f=ticks-n}
  {@const load=ease(f,.04,.30)}
  {@const squash=ease(f,.31,.74)}
  {@const release=n===0?ease(f,.81,.99):0}
  {@const close=squash-release}
  {@const exit=ease(p,.77,.91)}
  {@const strands=ease(f,.39,.58)-ease(f,.72,.84)}
  <g transform="translate(151 143) scale(1.13 .86)">{@render bowl()}</g>
  <g transform="translate(151 142)">{@render riced((n+ease(f,.47,.86))/2)}</g>
  <g transform="translate({144-35*exit} {73-55*exit})" opacity={1-exit}>
    <!-- Upper lever drives the round plunger down into the fixed perforated hopper. -->
    <path d="M16 -5 L112 -9 Q120 -9 120 -4 Q120 0 113 1 L17 5Z" fill="#92a6a7" stroke="#51666b"/>
    <path d="M65 -4 l45 -2" stroke="#d6e0d9" fill="none"/>
    <ellipse rx="24" ry="7" fill="#6d8080" stroke="#53676b"/>
    {#if f<.53}
      <g transform="translate({mix(-66,0,load)} {mix(-11,-1,load)-13*Math.sin(Math.PI*load)+15*squash}) rotate({9+load*10}) scale(.48 {.48*(1-squash)})">{@render potato()}</g>
    {/if}
    <path d="M-24 0 Q0 11 24 0 L18 26 Q0 32 -17 26Z" fill="#a8b8b8" stroke="#53676b"/>
    <path d="M-19 4 l5 16 m18 1 11 -2" stroke="#dce4db" fill="none" stroke-width="2"/>
    {#each holes as x (x)}<circle cx={x} cy={25-.009*x*x} r="1.25" fill="#546b6b" stroke="none"/>{/each}
    <g transform="rotate({mix(-22,-2,close)} -23 -4)">
      <path d="M-24 -6 L119 -9 Q126 -9 125 -3 Q125 0 119 0 L-23 0Z" fill="#bac9c6" stroke="#52676b"/>
      <path d="M-1 -2 H5 V9 H-1Z" fill="#91a5a4" stroke="#53696b" stroke-width="1.3"/>
      <ellipse cx="2" cy="10" rx="18" ry="4.8" fill="#bdccca" stroke="#687d80" stroke-width="1.4"/>
      <path d="M68 -6 L116 -7" stroke="#edf0e3" stroke-width="2"/>
    </g>
    <circle cx="-23" cy="-4" r="3.5" fill="#708483"/>
    {#if strands>0}
      {#each holes as x,i (x)}
        <path d="M{x} {27-.009*x*x} q{2.8*Math.sin(f*13+i)} 8 {i%2?1:-2} 15 t{(i-3)*1.3} {15+i%3*3}" fill="none" stroke="#eed39b" stroke-width="2.8" pathLength="1" stroke-dasharray="{strands} 2"/>
      {/each}
    {/if}
  </g>
  <g transform="translate(149 113)">{@render steam(p,ease(p,.18,.36)*(1-ease(p,.76,.98))*.74)}</g>
{/snippet}

{#snippet divide()}
  {@const ticks=4*part(p,.025,.94)}
  {@const k=Math.min(3,Math.floor(ticks))}
  {@const f=ticks-k}
  {@const cut=k%2?1:-1}
  {@const down=ease(f,.08,.56)-ease(f,.65,.92)}
  {@const next=ease(f,.84,1)}
  {@const baseX=heads[Math.floor(k/2)]+cut*11}
  {@const nextX=k===3?baseX:heads[Math.floor((k+1)/2)]-cut*11}
  {@render board()}
  {#each heads as x,i (x)}
    {@const left=ease(ticks,2*i+.56,2*i+.93)}
    {@const right=ease(ticks,2*i+1.56,2*i+1.93)}
    <g transform="translate({x} 122) scale(1.05 -1.05)">
      {@render head(i===1,left,right)}
    </g>
  {/each}
  {#if p<.995}<g opacity={1-ease(p,.94,.995)}>
    <ChefKnife transform="translate({mix(baseX,nextX,next)+cut*4*(1-down)*(1-next)} {mix(78,119,down)}) rotate({-98+mix(cut,k===3?cut:-cut,next)*13}) scale(.54) translate(48 22)"/>
  </g>{/if}
{/snippet}

{#snippet blanch()}
  {@render burner(160,172,.92)}<SoupVessel fill="#a0c9ca"/>
  {#each [false,true] as green,h (green)}
    {@const local=part(p,h?.49:.09,h?.85:.45)}
    {@const tip=ease(local,.05,.38)}
    {@const gone=ease(local,.75,.99)}
    {@const lip=h?197:125}
    {@const dir=h?-1:1}
    {#if gone<1}<g transform="translate({lip} 66) rotate({dir*34*tip}) scale({dir*.60} .53) translate(-70 0)" opacity={1-gone}>{@render bowl()}</g>{/if}
    {#each stems as s,i (s)}
      {@const d=potSites[3*h+i]}
      {@const at=.35+i*.10}
      {@const slide=1-ease(local,at-.19,at)}
      {@const fall=part(local,at,at+.22)}
      {@const dx=dir*(-44+13*s)*slide}
      {@const a=dir*.593*tip}
      <g transform="translate({mix(lip+dx*Math.cos(a),160+d[0],fall)} {mix(66+dx*Math.sin(a)-3*slide,112+d[1],fall*fall)}) rotate({mix(14*s+dir*27*tip,d[2],fall)}) scale({mix(.65,.68,fall)})">{@render crown(green)}</g>
    {/each}
  {/each}
  <ellipse cx="160" cy="112" rx="60" ry="15.2" fill="#b9dfdc" fill-opacity=".25" stroke="none"/>
  {@render bubbles(p,.96)}<g transform="translate(161 94)">{@render steam(p,.82)}</g>
  {#if p<.22}<g opacity={1-ease(p,.14,.22)}>{@render seasoning(part(p,0,.18),'salt',163,113,28)}</g>{/if}
{/snippet}

{#if step===1}{@render rinse(false)}
{:else if step===2}{@render boilPotatoes()}
{:else if step===3}{@render drain(false)}
{:else if step===4}<PierogiFilling step={1} progress={p}/><g transform="translate(145 80)">{@render steam(p,.45-.16*p)}</g>
{:else if step===5}{@render press()}
{:else if step===6}{@render rinse(true)}
{:else if step===7}{@render divide()}
{:else if step===8}{@render blanch()}
{:else if step===9}{@render drain(true)}{/if}
