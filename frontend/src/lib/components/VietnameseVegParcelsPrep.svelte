<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import CorePepper from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import CoreChilli from './ChiliConCarnePrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { pepperInterior } from './RatatouilleFood.svelte';
  import { cucumber } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  import { chilliSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[0,1,2,3,4], chilliCols=Array.from({length:11},(_,i)=>i), lengths=[0,1,2,3,4,5];
  const strips=sites(46);
  const vegetables=[{key:'carrot',x:142,y:76,w:136},{key:'left',x:91,y:116,w:88},{key:'right',x:196,y:116,w:88}];
  const carrotStarts=[-20,-53,-68,-51,-18];
  const carrotEnds=[61,66,67,65,58];
</script>

{#snippet blade(x:number,y:number,along=false)}
  <ChefKnife transform="translate({x} {y}) rotate({along?0:-104}) scale(.49) translate(48 22)"/>
{/snippet}
{#if step===3}
  {@const pan=ease(p,.47,.59)}
  <g transform="translate({mix(135,67,pan)} {mix(124,70,pan)}) scale({mix(.86,.43,pan)}) translate(-145 -117)"><CorePepper step={3} progress={part(p,.015,.48)}/></g>
  <g transform="translate({mix(266,189,pan)} {mix(59,127,pan)}) scale({mix(.37,.80,pan)}) translate(-163 -116)"><CoreChilli step={4} progress={.654*part(p,.56,.98)}/></g>
{:else if step===4}
  {@const long=8*part(p,.02,.53)}
  {@const cross=10*part(p,.54,.843)}
  {@const reserve=ease(p,.856,.965)}
  <g transform="translate(0 -66) scale(1 1.48)">{@render board()}</g>
  <g transform="translate(265 158) scale(.53 .72)">{@render plate()}</g>
  <defs>
    <g id="{id}-carrot" transform="translate(-68) scale(.97 .92)">{@render carrot()}</g>
    <g id="{id}-bell" transform="scale(.77 .45)">{@render pepperInterior(id,1,1)}</g>
    <g id="{id}-chilli"><path d="M-53 -4Q-52 -9 -40 -6Q-8 -1 4 1Q33 6 55 -4Q43 8 21 9Q-4 9 -34 1Q-47 -1 -53 -4Z" fill="#d7523c" stroke="#9f4233" stroke-width="1.3"/><path d="M-49 -4q25 4 48 9t47 -5" fill="none" stroke="#ef9971" stroke-width="2"/></g>
  </defs>
  {#each vegetables as v,k (v.key)}
    {@const first=k===0?0:4}
    {@const carrotRow=k===0}
    {@const contact=.08+.59*(252-(v.x-v.w/2))/208}
    {@const made=Math.max(0,Math.min(4,Math.floor(long-first-contact)+1))}
    <clipPath id="{id}-uncut{k}"><rect x="-73" y={-15+made*6} width="146" height={30-made*6}/></clipPath>
    {#if made<4}<g transform="translate({v.x} {v.y})" clip-path="url(#{id}-uncut{k})"><use href="#{id}-{carrotRow?'carrot':'bell'}"/></g>{/if}
    {#each rows as j (j)}
      {@const at=first+Math.min(3,j)+contact}
      {#if long>=at}
        {@const released=ease(long,at,at+.18)}
        {@const cy=-12+6*j}
        {@const left=carrotRow?carrotStarts[j]:j===0||j===4?-31:-39}
        {@const right=carrotRow?carrotEnds[j]:j===0||j===4?34:42}
        <g transform="translate({v.x+((j+k)%3-1)*9*released} {v.y+((j-2)*1.8-3)*released}) rotate({(j-2)*released} 0 {cy})">
          {#if released<1}
            <clipPath id="{id}-strip{k}-{j}"><rect x="-73" y={cy-3} width="146" height="6"/></clipPath>
            <g opacity={1-released} clip-path="url(#{id}-strip{k}-{j})"><use href="#{id}-{carrotRow?'carrot':'bell'}"/></g>
          {/if}
          <g transform="translate(0 {cy})" opacity={released} stroke-width="1">
            {#if carrotRow}
              <path d="M{left} 1Q{left+13} -1 {right-3} -2.6l3 1 -2 3Q6 1 {left} 2Z" fill="#f3a448" stroke="#b96931"/>
              <path d="M{left+9} .6L{right-5} -1.7" fill="none" stroke="#ffd28a"/>
            {:else}
              <path d="M{left} -2Q-13 3 2 2Q25 2 {right} -5l-1 4Q13 11 -12 6Q{left+5} 2 {left} -2Z" fill="#df6144" stroke="#a74233"/>
              <path d="M{left+6} -.2Q0 10 {right-4} -1.8" fill="none" stroke="#f59a69"/>
            {/if}
          </g>
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.54}
    {@const n=Math.min(7,Math.floor(long))}
    {@const f=long-n}
    {@const reset=ease(f,.77,1)}
    {@const y=(n<4?76:116)-9+6*(n%4)}
    <g opacity={1-ease(p,.523,.54)}>{@render blade(252-208*(part(f,.08,.67)-reset),y-13*(1-ease(f,0,.08))-16*Math.sin(reset*Math.PI),true)}</g>
  {/if}
  {#each [145,157] as y,r (y)}
    {#each chilliCols as j (j)}
      {@const left=-55+10*j}
      {@const at=.07+.52*(y+8-127)/42}
      {@const free=ease(cross,Math.min(j,9)+at,Math.min(j,9)+at+.14)}
      {@const x=145+left+5}
      {@const spread=(j-10)*2.25*free}
      <clipPath id="{id}-pod{r}-{j}"><rect x={left} y="-12" width="10" height="25"/></clipPath>
      {#if free<1}<g transform="translate({145+spread} {y})" opacity={1-free}><use href="#{id}-chilli" clip-path="url(#{id}-pod{r}-{j})"/></g>{/if}
      {#if free>0}<g transform="translate({mix(x+spread,265+(j-5)*4.65+(r?1.5:-1.5),reserve)} {mix(y+Math.sin(j)*1.6,156+r*4.5+2*Math.sin(j*2.7),reserve)-30*Math.sin(reserve*Math.PI)}) rotate({(j%3-1)*11}) scale({mix(.78,.55,reserve)})" opacity={free}>{@render chilliSlice(r+j)}</g>{/if}
    {/each}
  {/each}
  {#if p>=.535 && p<.859}
    {@const n=Math.min(9,Math.floor(cross))}
    {@const f=cross-n}
    <g opacity={ease(p,.535,.55)-ease(p,.839,.859)}>{@render blade(100+10*(n+(n<9?ease(f,.83,1):0)),127+42*(part(f,.07,.59)-ease(f,.64,.83)))}</g>
  {:else if p>=.843 && p<.985}
    <g opacity={ease(p,.843,.856)-ease(p,.965,.985)}><ChefKnife transform="translate({mix(95,239,reserve)} {mix(159,157,reserve)-30*Math.sin(Math.PI*reserve)}) rotate(4) scale(.81) translate(48 22)"/></g>
  {/if}
{:else if step===5}
  {@const t=7*part(p,.05,.91)}
  {@const n=Math.min(6,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.03,.64)}
  {@const pass=down-ease(f,.67,1)}
  {@const used=(n+down)/7}
  {@const x=179-14*pass}
  {@const y=65+55*pass}
  {@render board()}
  <g transform="translate({40*ease(p,.92,.99)} {-44*ease(p,.92,.99)})" opacity={1-ease(p,.92,.99)}><BoxGrater/></g>
  {#if used<1}
    <clipPath id="{id}-cuke"><rect x="-50" y="-17" width={100*(1-used)} height="34"/></clipPath>
    <g transform="translate({x} {y}) rotate(20) scale(1.05) translate({-50+100*used})" clip-path="url(#{id}-cuke)">{@render cucumber()}</g>
  {/if}
  {#each strips as s (s.i)}
    {@const j=Math.floor(s.i*7/strips.length)}
    {@const at=j+.12+.38*(s.i%7)/6}
    {@const fly=part(t,at,at+.41)}
    {#if fly>0}<g transform="translate({mix(161+(s.i%4-2)*3,153+47*s.x,fly)} {mix(137,154+9*s.y,fly*fly)}) rotate({mix(78,s.angle*.55,fly)})">
      <path d="M-10 0q5 -3 10 -.6t10 -1.6" stroke={s.i%4?'#a6bd7f':'#547e50'} stroke-width="3.2" fill="none"/><path d="M-10 -.5q5 -3 10 -.6t10 -1.6" stroke={s.i%4?'#e1edb9':'#94b475'} stroke-width="1.55" fill="none"/>
    </g>{/if}
  {/each}
{:else if step===10}
  {@const t=5*part(p,.03,.94)}
  {@const n=Math.min(4,Math.floor(t))}
  {@const f=t-n}
  {@render board()}
  <defs><g id="{id}-noodles" transform="scale(2.15 1.40)"><NoodleNest/></g></defs>
  {#each lengths as j (j)}
    {@const free=ease(t,Math.min(j,4)+.56,Math.min(j,4)+.78)}
    {@const x=-87+j*29}
    <clipPath id="{id}-length{j}"><rect {x} y="-35" width="29" height="70"/></clipPath>
    <g transform="translate({173+(j-4)*5.8*free} {121+(j%2?7:-6)*free}) rotate({(j%2?9:-9)*free} {x+14.5} 0)"><use href="#{id}-noodles" clip-path="url(#{id}-length{j})"/></g>
  {/each}
  <g opacity={1-ease(p,.94,.98)}>{@render blade(115+29*(n+(n<4?ease(f,.82,1):0)),92+53*(part(f,.06,.56)-ease(f,.62,.82)))}</g>
  {#if p>.40}<g opacity={ease(p,.40,.55)} stroke="#7a624b" stroke-width="1.35"><path d="M64 149v6m0 -3h29m0 -3v6" fill="none"/><text x="78.5" y="165" text-anchor="middle" stroke="none" fill="#594735" font-size="11">2 cm</text></g>{/if}
{/if}
