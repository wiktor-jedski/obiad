<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Press from './PaprikaCreamPorkStewPrep.svelte';
  import { board, bowl, sieve, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { additions, openedCan, veg } from './ChiliConCarneFood.svelte';
  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const seeds=[-40,-33,-25,-16,-7,4,15,23];
  const sides=[-1,1];
  const columns=Array.from({ length:16 },(_,i)=>i);
  const cutEdge=(i:number)=>-52+i*6.25;
  const vein=(x:number)=>x < -42 ? -6+(x+42)*.53 : x < 6 ? -6+(x+42)*.215 : 4.3-(x-6)*(x-6)*.0057;
  const pulses=additions.filter(s=>s.kind!=='pepper');
</script>

<defs>
  <g id="{id}-pod">{@render chilli(false)}</g>
  <g id="{id}-open">
    <path d="M-48 1 Q-54 -6 -47 -10 Q-40 -13 -24 -8 Q-8 -3 6 -1 Q27 3 46 -5 Q39 4 25 7 Q2 13 -19 8 Q-37 3 -48 1Z" fill="#d65136" stroke="#943e31" stroke-width="1.6" />
    <path d="M-47 -4 Q-47 -10 -37 -8 Q-19 -3 1 1 Q25 6 40 -2 Q28 7 11 8 Q-10 9 -30 2 Q-43 0 -47 -4Z" fill="#ef996d" stroke="#d76c4c" stroke-width="1" />
  </g>
  <clipPath id="{id}-top"><path d="M-66 -30H53V-8 Q28 7 6 4 Q-15 1 -42 -6 L-66 -18Z" /></clipPath>
  <clipPath id="{id}-bottom"><path d="M-66 26H53V-8 Q28 7 6 4 Q-15 1 -42 -6 L-66 -18Z" /></clipPath>
</defs>

{#snippet halving()}
  {@const score=ease(p,.025,.22)}
  {@const edge=mix(-64,49,score)}
  {@const open=ease(p,.22,.33)}
  {@const sink=ease(p,.67,.76)}
  {@const wash=part(p,.77,.98)}
  <g transform="translate({-325*sink} 0)">{@render board()}<g transform="translate(59 114) scale(.33 .85)">{@render plate()}</g></g>
  <g transform="translate({330*(1-sink)} 0)">
    <g transform="translate(163 149) scale(1.09 .78)">{@render bowl()}</g>
    <g transform="translate(161 119) scale(1.29 .96)">{@render sieve()}</g>
  </g>
  <clipPath id="{id}-whole"><rect x={edge} y="-35" width={Math.max(0,51-edge)} height="74" /></clipPath>
  <clipPath id="{id}-scored"><rect x="-66" y="-35" width={66+edge} height="74" /></clipPath>
  <g transform="translate(163 116) scale(1.42 1.26)">
    {#if score<1}<g clip-path="url(#{id}-whole)"><use href="#{id}-pod" /></g>{/if}
    {#each sides as side,h (side)}
      {@const scrape=part(p,.335+h*.155,.488+h*.155)}
      {@const draw=ease(scrape,.12,.64)}
      {@const carry=ease(scrape,.64,.91)}
      {@const ox=mix(29,-46,draw)}
      {@const dy=side*(.8*score+open*(13.6-11*sink))}
      <g transform="translate(0 {dy})">
        {#if open<1}<g transform="scale(1 {1-open})" clip-path="url(#{id}-scored)"><g clip-path="url(#{id}-{h===0?'top':'bottom'})"><use href="#{id}-pod" /></g></g>{/if}
        {#if open>0}
          <g transform="translate(0 {3*sink-13*Math.sin(Math.PI*sink)}) scale(1 {open*(1-.55*sink)})"><use href="#{id}-open" /></g>
          {#each seeds as seed,i (seed)}
            {@const sx=Math.min(seed,ox+(i%3)*1.6)}
            {@const sx2=mix(sx,-76+(i%4)*2+h*3,carry)}
            {@const sy=mix(vein(sx)+((i%2)-.5)*2,-dy-4+Math.floor(i/4)*3+h*4,carry)}
            <ellipse cx={sx2-229*sink} cy={sy-12*Math.sin(Math.PI*carry)} rx="2.1" ry="1.45" fill="#fbe3a5" stroke="#bc8d54" stroke-width=".6" opacity={open} />
          {/each}
          {#if h===0}
            <!-- Lift out the stem and the attached end of the seed rib on the first pass. -->
            <g transform="translate({-31*carry-229*sink} {(-4-dy)*carry-12*Math.sin(Math.PI*carry)})" opacity={open}>
              <path d="M-44 -9 q-10 -1 -15 -10 l-3 2 q3 10 15 13 l6 1Z" fill="#708a49" stroke="#556836" stroke-width="1.1" />
            </g>
          {/if}
          {#if scrape>0 && scrape<1}
            <g transform="translate({mix(ox,-73,carry)} {mix(vein(ox),-dy-2,carry)-12*Math.sin(Math.PI*carry)-17*(1-ease(scrape,0,.12))-19*ease(scrape,.91,1)}) scale(.50)">{@render spoon()}</g>
          {/if}
        {/if}
      </g>
    {/each}
    {#if p<.31}<ChefKnife transform={`translate(${edge} ${vein(edge)-19*(1-ease(p,0,.025))-36*open}) scale(-.36 .36) translate(48 22)`} />{/if}
  </g>
  {#if sink>0}
    {@const sweep=115+94*ease(wash,.08,.72)}
    <g transform="translate({330*(1-sink)} 0)"><path d="M28 34 Q50 21 {sweep-36} 34" fill="none" stroke="#94a9a9" stroke-width="6" />{@render shower(sweep,41,67,ease(wash,0,.09)-ease(wash,.81,.94))}</g>
    {#if wash>.05 && wash<.94}
      {#each [-9,1,8] as dx (dx)}<path d="m0 0 -2 -3 m5 2 2 -3" transform="translate({sweep+dx} {118+(dx%3)*3})" fill="none" stroke="#a4dbe2" stroke-width="1.6" />{/each}
    {/if}
  {/if}
{/snippet}

{#snippet fineChop()}
  {@const length=part(p,.02,.30)*2}
  {@const cross=part(p,.31,.94)*15}
  {@const col=Math.min(14,Math.floor(cross))}
  {@const phase=cross-col}
  {@render board()}
  <g transform="translate(168 117) scale(1.42 1.16)">
    {#each sides as h,row (h)}
      {@const contact=row===0?.30:.57}
      {@const count=Math.min(15,Math.floor(cross+1-contact))}
      {@const pushed=col+ease(phase,contact,contact+.28)}
      {@const first=part(length-row)}
      {@const score=ease(first,.10,.69)}
      {@const edge=mix(-52,48,score)}
      {@const spread=ease(first,.69,.97)}
      <g transform="translate(0 {h*16})">
        {#if score<1}
          <clipPath id="{id}-unslit{row}"><rect x={edge} y="-23" width={48-edge} height="49" /></clipPath>
          <g clip-path="url(#{id}-unslit{row})"><use href="#{id}-open" /></g>
        {/if}
        <clipPath id="{id}-length{row}"><rect x="-52" y="-23" width={52+edge} height="49" /></clipPath>
        {#each sides as side,r (side)}
          <g transform="translate(0 {side*(.5*score+2*spread)})" clip-path="url(#{id}-length{row})">
            {#if count<15}
              <clipPath id="{id}-tail-{row}-{r}"><rect x={cutEdge(count)} y="-22" width={50-cutEdge(count)} height="45" /></clipPath>
              <g clip-path="url(#{id}-tail-{row}-{r})"><g clip-path="url(#{id}-{r?'bottom':'top'})"><use href="#{id}-open" /></g></g>
            {/if}
          </g>
          {#each columns as c (c)}
            {#if c<count || (c===15 && count===15)}
              {@const slide=ease(cross,Math.min(c,14)+contact,Math.min(c,14)+contact+.28)}
              {@const dist=c===15 ? 2*slide : -1.85*Math.max(0,pushed-c)}
              {@const x=cutEdge(c)+3.125}
              {@const scatter=(c*7+r*3+row)%5-2}
              <clipPath id="{id}-bit-{row}-{r}-{c}"><rect x={cutEdge(c)} y="-22" width="6.25" height="46" /></clipPath>
              <g transform="translate({dist} {side*(2.5+.65*(c%3)*slide)+1.4*scatter*slide}) rotate({scatter*9*slide} {x} {vein(x)})"><g clip-path="url(#{id}-bit-{row}-{r}-{c})"><g clip-path="url(#{id}-{r?'bottom':'top'})"><use href="#{id}-open" /></g></g></g>
            {/if}
          {/each}
        {/each}
        {#if first>0 && first<1}<g opacity={ease(first,0,.08)-ease(first,.90,1)}><ChefKnife transform={`translate(${edge} ${vein(edge)-16*(1-ease(first,0,.10))-26*spread}) scale(-.46 .46) translate(48 22)`} /></g>{/if}
      </g>
    {/each}
  </g>
  {#if p>=.30 && p<.985}
    {@const down=ease(phase,.06,.57)-ease(phase,.61,.86)}
    {@const x=168+1.42*cutEdge(col+1+ease(phase,.86,1))}
    <g opacity={ease(p,.30,.31)-ease(p,.94,.985)}><ChefKnife transform={`translate(${x} ${95+57*down}) rotate(-106) scale(.63) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet crush()}
  {@const stroke=part(p,.025,.90)}
  <!-- Use the first loading stroke of the two-clove press, without its waiting clove. -->
  <clipPath id="{id}-press"><rect x="76" y="0" width="244" height="122" /></clipPath>
  <g transform="translate(145 140) scale(.97 .88)">{@render bowl()}</g>
  {@const amount=ease(stroke,.56,.75)}
  {#if amount>0}<g transform="translate(145 137) scale({.94*amount})">{@render garlicMash()}</g>{/if}
  <g opacity={1-ease(p,.91,.995)} transform="translate(0 {-19*ease(p,.91,.995)})" clip-path="url(#{id}-press)"><Press step={8} progress={.49*stroke} /></g>
{/snippet}

{#snippet drain()}
  {@const caught=.54*ease(p,.23,.49)+.46*ease(p,.58,.84)}
  <g transform="translate(158 148) scale(.96 .86)">{@render bowl()}
    {#if caught>0}<ellipse rx={57*Math.sqrt(caught)} ry={11.7*Math.sqrt(caught)} fill="#ba9b69" stroke="#977d56" />{/if}
  </g>
  {#each [0,1] as h (h)}
    {@const time=part(p,.015+h*.35,.57+h*.35)}
    {@const tip=ease(time,.05,.35)-ease(time,.69,.83)}
    {@const left=h===0}
    {@const sign=left?1:-1}
    {@const away=ease(time,.73,1)}
    {@const x=(left?73:242)+sign*(34*tip-102*away)}
    {@const y=65-14*tip-22*away}
    {@const stream=ease(time,.29,.34)-ease(time,.66,.72)}
    {#if away<1}
      <g transform="translate({x} {y}) rotate({sign*96*tip}) scale(.83) translate({-sign*19} 0)">{@render openedCan(left?'corn':'bean',1-ease(time,.30,.67))}</g>
    {/if}
    {#if stream>0}<path d="M{x} {y} Q{x+sign*11} {y+7} {left?138:179} 108" fill="none" stroke={left?'#d8bf80':'#96695a'} stroke-width={5.5*stream} />{/if}
    {#each [-14,-3,9] as dx,k (dx)}
      {@const f=(time*6+k*.32)%1}
      {@const drip=ease(time,.39,.45)-ease(time,.86+k*.025,.93+k*.025)}
      {#if drip>0}<path d="M0 -3 q-4 5 0 6 q4 -1 0 -6Z" transform="translate({158+dx+sign*9} {135+14*f*f})" opacity={drip} fill={left?'#d3b77f':'#a97a64'} stroke="none" />{/if}
    {/each}
  {/each}
  <g transform="translate(158 104) scale(1.04 .91)">{@render sieve()}</g>
  {#each pulses as s (s.i)}
    {@const left=s.kind==='corn'}
    {@const time=part(p,.015+(left?0:.35),.57+(left?0:.35))}
    {@const fall=part(time,.30+.225*s.i/46,.48+.225*s.i/46)}
    {#if fall>0}<g transform="translate({mix(left?107:208,158+49*s.y,fall)} {mix(51,102-9*s.x,fall*fall)}) rotate({s.angle+65*(1-fall)}) scale(.78)">{@render veg(s.kind)}</g>{/if}
  {/each}
{/snippet}

{#if step===4}{@render halving()}
{:else if step===5}{@render fineChop()}
{:else if step===6}{@render crush()}
{:else if step===11}{@render drain()}{/if}
