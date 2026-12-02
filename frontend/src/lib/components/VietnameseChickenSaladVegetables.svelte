<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { half } from './SesameCucumberSaladFood.svelte';
  import { bulb } from './RadishPieFood.svelte';
  import { radishSlice } from './BulgarianGreenSaladPrep.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ribbon } from './VietnameseChickenSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cuts=[0,1,2,3,4];
  const cb=(j:number)=>2*j/5-1;
  const carrotBand=(j:number)=>`M-2 ${1+cb(j)*3} Q65 ${cb(j)*17} 144 ${cb(j)*18} V${cb(j+1)*18} Q65 ${cb(j+1)*17} -2 ${1+cb(j+1)*3}Z`;
  const cucumberBands=[[-13,-7],[-7,-3.1],[6.8,13],[2.25,6.8]];
  const radishRows=[95,122,149];
  const slices=[0,1,2,3,4,5,6,7,8];
  const mintStems=[{x:55,y:149,dx:114,dy:-54},{x:58,y:152,dx:119,dy:-23},{x:61,y:155,dx:113,dy:3}];
  const leaves=mintStems.flatMap((s,r)=>[.39,.67,.91].flatMap((t,j)=>[-1,1].map(side=>({key:`${r}-${j}-${side}`,x:s.x+t*s.dx,y:s.y+t*s.dy,angle:Math.atan2(s.dy,s.dx)*180/Math.PI+side*(j===2?31:40),k:(j===2?.62:.72)-.04*r}))));
</script>

{#snippet onionHalf()}
  <path d="M-36 0Q-34 -21 -16 -29Q-4 -38 3 -32Q31 -27 36 0Q10 7 -14 5Z" fill="#9f5d80" stroke="#763f61"/>
  <path d="M-34 -1Q-31 -21 -13 -27Q2 -34 17 -24Q29 -17 33 -.8Q8 3 -34 -1Z" fill="#e6c6d9" stroke="#a26187" stroke-width="1.3"/>
  <path d="M-29 -2Q-22 -23 -3 -27Q18 -27 28 -2M-22 -2Q-15 -19 -2 -21Q14 -20 21 -2M-14 -1Q-8 -14 0 -15Q10 -13 13 -2M-7 -1Q-1 -16 6 -1" fill="none" stroke="#aa7294" stroke-width="1.65"/>
{/snippet}

{@render board()}
{#if step===10}
  {@const time=9*part(p,.035,.83)}
  {@const discard=ease(p,.845,.92)}
  {@const scrapX=261+105*ease(p,.94,.995)}
  <g transform="translate({scrapX} 61) scale(.41 .50)">{@render plate()}</g>
  <defs>
    <g id="{id}-carrot">{@render carrot()}</g><g id="{id}-cucumber">{@render half()}</g>
    {#each cuts as j (j)}<clipPath id="{id}-carrotBand{j}"><path d={carrotBand(j)}/></clipPath>{/each}
    <clipPath id="{id}-core"><rect x="-45" y="-3.1" width="90" height="5.35"/></clipPath>
  </defs>
  <g transform="translate(52 99) scale(.87 .86)">
    {#each cuts as j (j)}
      {@const sweep=ease(time-j,.08,.70)}
      {#if sweep<1}<clipPath id="{id}-carrotFront{j}"><rect x="-2" y="-23" width={146*(1-sweep)} height="46"/></clipPath><g clip-path="url(#{id}-carrotBand{j})"><use href="#{id}-carrot" clip-path="url(#{id}-carrotFront{j})"/></g>{/if}
    {/each}
  </g>
  <g transform="translate(115 138) scale(1.46 1.16)">
    {#each cucumberBands as band,j (band)}
      {@const sweep=ease(time-5-j,.08,.70)}
      {#if sweep<1}<clipPath id="{id}-cukeBand{j}"><rect x="-45" y={band[0]} width={90*(1-sweep)} height={band[1]-band[0]}/></clipPath><use href="#{id}-cucumber" clip-path="url(#{id}-cukeBand{j})"/>{/if}
    {/each}
  </g>
  <g transform="translate({mix(115,scrapX,discard)} {mix(138,60,discard)-22*Math.sin(discard*Math.PI)}) scale({mix(1.46,.65,discard)} {mix(1.16,1.3,discard)})"><use href="#{id}-cucumber" clip-path="url(#{id}-core)"/></g>
  {#each slices as i (i)}
    {@const green=i>=5}
    {@const j=green?i-5:i}
    {@const f=part(time-i)}
    {@const sweep=ease(f,.08,.70)}
    {@const drop=ease(f,.70,.99)}
    {@const at=1-sweep}
    {@const sy=green?138+1.16*(cucumberBands[j][0]+cucumberBands[j][1])/2:99+.86*(2*(j+.5)/5-1)*mix(1.8,15,at)}
    {#if sweep>0}<g transform="translate({mix(mix(51,178,at),186+j%2*4,drop)} {mix(sy,(green?132:88)+j*8,drop)-7*Math.sin(Math.PI*drop)})">{@render ribbon(green,79*sweep,6*sweep,i)}</g>{/if}
  {/each}
  {#if time<9}
    {@const i=Math.min(8,Math.floor(time))}
    {@const f=time-i}
    {@const j=i>=5?i-5:i}
    {@const sweep=ease(f,.08,.70)}
    {@const back=ease(f,.73,1)}
    {@const at=1-sweep+back}
    {@const sy=i>=5?138+1.16*(cucumberBands[j][0]+cucumberBands[j][1])/2:99+.86*(2*(j+.5)/5-1)*mix(1.8,15,at)}
    {@const next=i<4?99+.86*(2*(j+1.5)/5-1)*15:i<8?138+1.16*(cucumberBands[Math.max(0,i-4)][0]+cucumberBands[Math.max(0,i-4)][1])/2:sy}
    <g transform="translate({mix(51,178,at)} {mix(sy,next,back)-17*Math.sin(back*Math.PI)-16*(1-ease(p,0,.032))}) rotate(87) scale(.96) translate(0 -3)" opacity={1-ease(time,8.73,9)}>{@render peeler()}</g>
  {/if}
  {#if p>.83 && p<.946}<g transform="translate({mix(115,261,discard)} {mix(138,60,discard)-22*Math.sin(discard*Math.PI)-19*(1-ease(p,.83,.845))-19*ease(p,.92,.946)}) scale(.61)" opacity={ease(p,.83,.84)-ease(p,.93,.946)}>{@render tongs(1-ease(p,.837,.845)+ease(p,.92,.93))}</g>{/if}
{:else if step===11}
  {@const t=14*part(p,.03,.956)}
  <defs><g id="{id}-radish" transform="scale(.94 .72) rotate(-75)">{@render bulb()}</g><g id="{id}-onion">{@render onionHalf()}</g></defs>
  {#each [0,1] as kind (kind)}
    {@const start=kind?6:0}
    {@const count=kind?8:6}
    {@const cx=kind?208:103}
    {@const left=kind?-38:-21}
    {@const right=kind?38:24}
    {@const width=(right-left)/(count+1)}
    {#each (kind?[136]:radishRows) as cy,r (cy)}
      {@const contact=kind?.55:.08+.52*(cy+6-75)/86}
      {#each slices as c (c)}
        {#if c<=count}
          {@const release= start+Math.min(count-1,c)+contact}
          {@const detached=ease(t,release,release+.24)}
          {@const mid=left+(c+.5)*width}
          {@const dest=kind?152+c*13:49+c*11.7}
          {@const extent=Math.sqrt(1-((c+.5)/(count+1)*2-1)**2)}
          <clipPath id="{id}-slice{kind}-{r}-{c}"><rect x={left+c*width} y="-45" width={width} height="77"/></clipPath>
          <g transform="translate({mix(cx+mid,dest,detached)} {cy+(kind?-10:0)*detached})">
            {#if detached<1}<g transform="translate({-mid} 0)" opacity={1-detached}><use href="#{id}-{kind?'onion':'radish'}" clip-path="url(#{id}-slice{kind}-{r}-{c})"/></g>{/if}
            {#if detached>0}<g opacity={detached}>
              {#if kind}<g transform="rotate(-83) scale({.85+1.03*extent} {.90*extent})">{@render halfMoon()}</g>
              {:else}<g transform="rotate(-7) scale({(.22+.17*detached)*extent} {.85*extent})">{@render radishSlice()}</g>{/if}
            </g>{/if}
          </g>
        {/if}
      {/each}
    {/each}
  {/each}
  {#if p<.99}
    {@const k=Math.min(13,Math.floor(t))}
    {@const f=t-k}
    {@const at=(n:number)=>n<6?82+45*(n+1)/7:170+76*(n-5)/9}
    {@const y0=k<6?75:83}
    {@const y1=k<6?161:144}
    {@const tip=y0+(y1-y0)*(part(f,.08,k<6?.60:.55)-ease(f,.63,.83))}
    <g opacity={1-ease(p,.956,.99)}><ChefKnife transform="translate({mix(at(k),at(Math.min(13,k+1)),ease(f,.84,1))} {tip}) rotate(-106) scale(.62) translate(48 22)"/></g>
  {/if}
{:else if step===12}
  {@const t=leaves.length*part(p,.025,.97)}
  <g transform="translate(236 125) scale(.66 .86)">{@render plate()}</g>
  {#each mintStems as s (s)}<path d="M{s.x} {s.y}l{s.dx} {s.dy}" fill="none" stroke="#608253" stroke-width="3"/><path d="M{s.x+3} {s.y-1}l{s.dx-6} {s.dy+2}" fill="none" stroke="#b2ca88" stroke-width="1"/>{/each}
  {#each leaves as l,i (l.key)}
    {@const f=part(t-i)}
    {@const pick=ease(f,.21,.76)}
    {@const x=mix(l.x,212+(i%6)*8.7,pick)}
    {@const y=mix(l.y,117+Math.floor(i/6)*6,pick)-31*Math.sin(Math.PI*pick)}
    <g transform="translate({x} {y}) rotate({mix(l.angle,(i*43)%95-47,pick)}) scale({l.k}) translate(18 -3)">{@render mint()}</g>
  {/each}
  {#if t<leaves.length}
    {@const i=Math.floor(t)}
    {@const l=leaves[i]}
    {@const f=t-i}
    {@const pick=ease(f,.21,.76)}
    {@const reach=ease(f,.01,.15)-ease(f,.83,1)}
    <g transform="translate({mix(l.x,212+i%6*8.7,pick)+5} {mix(l.y,117+Math.floor(i/6)*6,pick)-31*Math.sin(Math.PI*pick)-17*(1-reach)}) scale(.49)" opacity={reach}>{@render tongs(1-ease(f,.10,.20)+ease(f,.76,.85))}</g>
  {/if}
{/if}
