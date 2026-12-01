<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Split from './ChiliConCarnePrep.svelte';
  import Cube from './BeefStewPrep.svelte';
  import Processor from './FlamicheDough.svelte';
  import Mortar from './LambBiryaniPrep.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { aromatic, chopped, kinds, limeLeaf, paste, stalk } from './BeefRendangFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const peppers=sites(11), load=sites(42);
  const slices=[0,1,2,3,4,5,6];
  const leaves=[91,167,243];
  const stalkEdges=[-91,-30,31,93];
  const stemShift=[-12,0,12];
  // At this fixed pose the pestle is clear of the mortar lip, with its head fully visible.
  const pestlePose=.927;
  const pestleRetreat=ease(pestlePose,.85,.98);
  const groups=kinds.map((kind,i)=>({kind,bay:Math.floor(i/3),row:i%3,x:101+119*Math.floor(i/3),y:88+28*(i%3)}));
</script>

{#snippet soak()}
  {@const t=part(p,.035,.61)}
  {@const soft=ease(p,.53,.94)}
  <g transform="translate(169 116) scale(1.38 1.24)">{@render bowl()}<ellipse rx="63.8" ry="13.8" fill="#b3d5d3" stroke="none"/><ellipse rx="63.8" ry="13.8" fill="#b8a693" opacity={soft*.68} stroke="none"/></g>
  <g transform="translate(202 85)">{@render steam(p,.48)}</g>
  {#if t<1}<g transform={tipPose(t,132,66,54,67)}>{@render plate()}</g>{/if}
  {#each peppers as s (s.i)}
    {@const swell=ease(p,.46+s.i*.011,.83+s.i*.009)}
    <g transform="{feedPose(t,132,66,54,s.x,s.y,s.i/10,169+s.x*68,115+14.2*s.y)} rotate({s.angle*.22+9*Math.sin(soft*Math.PI)*s.y}) scale({.22+.17*swell} {.28+.28*swell})">
      {@render chilli(false)}
      <g opacity={1-swell*.87} fill="none" stroke="#733f2d" stroke-width="2.8"><path d="m-43 -6 5 1 -2 5m8 -8 6 3 -2 4m8 -5 5 3 -3 3m9 -4 5 3 -1 3m9 -3 4 2"/></g>
    </g>
  {/each}
  <g opacity={ease(t,.35,.72)} fill="none" stroke="#e1eee0" stroke-width="1.7"><path d="M94 118q7 4 19 3m18 -17q9 -3 18 -2m29 19q8 1 17 -2m22 -12q8 0 15 3"/></g>
{/snippet}

{#snippet chopAromatics()}
  {@const cycle=12*part(p,.025,.94)}
  {@const pass=Math.min(11,Math.floor(cycle))}
  {@const f=cycle-pass}
  {@const advance=ease(f,.80,.99)}
  {@render board()}
  {#each groups as g (g.kind)}
    {@const local=cycle-6*g.bay}
    {@const hit=.08+.56*(g.y-77)/81}
    {@const count=Math.max(0,Math.min(6,Math.floor(local+1-hit)))}
    {@const left=-39+11*count}
    <g transform="translate({g.x} {g.y})">
      {#if count<6}<clipPath id="{id}-rest-{g.kind}"><rect x={left} y="-17" width={78-11*count} height="34"/></clipPath><g clip-path="url(#{id}-rest-{g.kind})">{@render aromatic(g.kind)}</g>{/if}
      {#each slices as c (c)}
        {#if c<count || (c===6 && count===6)}
          {@const contact=Math.min(c,5)+hit}
          {@const slide=ease(local,contact,contact+.22)}
          {@const cx=-33.5+11*c+(c===6?2:-2)*slide}
          {#each [-1,1] as side (side)}<g transform="translate({cx+side*(c%2)*.7} {side*(2.5+2.6*slide)}) rotate({side*(5+c*2)*slide}) scale(.83 .73)">{@render chopped(g.kind,c+(side+1)/2)}</g>{/each}
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.975}
    {@const x=101+119*Math.floor(pass/6)-39+11*(1+pass%6)}
    {@const nx=pass===11?x:101+119*Math.floor((pass+1)/6)-39+11*(1+(pass+1)%6)}
    {@const down=part(f,.08,.64)-ease(f,.66,.80)}
    <g opacity={1-ease(p,.94,.975)}><ChefKnife transform={`translate(${mix(x,nx,advance)} ${77+81*down}) rotate(-105) scale(.55) translate(48 22)`}/></g>
  {/if}
{/snippet}

{#snippet process()}
  {@const t=part(p,.02,.40)}
  {@const close=ease(p,.36,.48)-ease(p,.86,.98)}
  {@const run=part(p,.48,.86)}
  {@const spin=Math.sin(run*8*Math.PI)}
  {@const fine=ease(p,.49,.86)}
  <!-- Isolate the existing empty food processor and its matching lid, not the flour or dough. -->
  <defs>
    <clipPath id="{id}-body"><rect x="90" y="72" width="155" height="106"/></clipPath>
    <clipPath id="{id}-lid"><path d="M-59 -43q0 -3 5 -3h32l4 -19h-1v-4h31v4h-2l3 19h41q5 0 5 5v2q0 4 -5 4H-54q-6 0 -6 -5Z"/></clipPath>
  </defs>
  <g transform="translate({19+spin} 3)" clip-path="url(#{id}-body)"><Processor step={1} progress={0}/></g>
  {#if t<1}<g transform={tipPose(t,147,55,49,67)}>{@render plate()}</g>{/if}
  {#if fine>0}<g transform="translate({180+spin} 133) scale({.6+1.40*fine} {.57+1.18*fine})" opacity={Math.min(1,fine*4)}>{@render paste()}</g>{/if}
  {#if fine<1}{#each load as s (s.i)}
    <g transform="{feedPose(t,147,55,49,s.x,s.y,s.i/41,180+41*s.x,132+8*s.y-7*(1-s.x*s.x))} translate({spin*s.y*4} {-2*Math.abs(spin)}) rotate({s.angle+spin*25}) scale({1-fine})">{@render chopped(kinds[s.i%6],s.i)}</g>
  {/each}{/if}
  <circle cx={215+spin} cy="163" r="6" fill="#dbac55" stroke="none" opacity={Math.abs(spin)}/>
  {#if close>0}<g transform="translate({180+spin+65*(1-close)} {125-54*(1-close)}) rotate({12*(1-close)})" opacity={Math.min(1,close*4)} clip-path="url(#{id}-lid)"><g transform="translate(-161 -122)"><Processor step={2} progress={1}/></g></g>{/if}
{/snippet}

{#snippet stalkWork(pound:boolean)}
  {@const cut=2*part(p,.09,.84)}
  {@const at=Math.min(1,Math.floor(cut))}
  {@const f=cut-at}
  {@const pounding=6*part(p,.06,.91)}
  {@const stroke=Math.min(5,Math.floor(pounding))}
  {@const phase=pounding-stroke}
  {@const easeAcross=ease(phase,.68,1)}
  {@render board()}
  <g transform="translate(160 120)">
    {#each stemShift as shift,i (shift)}
      {@const separated=pound?1:ease(cut,(i===2?1:0)+.46,(i===2?1:0)+.76)}
      {@const bruise=pound?(.53*ease(pounding,2*i+.44,2*i+.61)+.47*ease(pounding,2*i+1.44,2*i+1.61)):0}
      {@const dx=shift*separated}
      {@const cy=(stalkEdges[i]+stalkEdges[i+1])/2}
      <clipPath id="{id}-section{i}"><rect x={stalkEdges[i]} y="-17" width={stalkEdges[i+1]-stalkEdges[i]} height="34"/></clipPath>
      <g transform="translate({dx} {(i-1)*3*separated}) rotate({(i-1)*5*separated} {cy} 0) scale(1 {1+.26*bruise})" clip-path="url(#{id}-section{i})">{@render stalk(bruise)}</g>
    {/each}
  </g>
  {#if pound}
    {@const pos=(n:number)=>160+(stalkEdges[Math.floor(n/2)]+stalkEdges[Math.floor(n/2)+1])/2+stemShift[Math.floor(n/2)]+(n%2?12:-12)}
    {@const down=ease(phase,.09,.50)-ease(phase,.57,.84)}
    <g transform="translate({mix(pos(stroke),pos(Math.min(5,stroke+1)),easeAcross)} {77+38*down+(Math.floor(stroke/2)-1)*3-22*ease(p,.91,.985)}) rotate({27-8*down})" opacity={1-ease(p,.91,.99)}>
      <clipPath id="{id}-pestle"><rect x="-45" y="-112" width="118" height="91.4"/></clipPath>
      <g transform="rotate(-26) translate({-24*pestleRetreat} {6+40*pestleRetreat})"><g clip-path="url(#{id}-pestle)"><g transform="scale({1/1.16}) translate(-150 -121)"><Mortar step={1} progress={pestlePose}/></g></g></g>
    </g>
  {:else if p<.96}
    {@const x=160+stalkEdges[at+1]+(at===0?61*ease(f,.76,1):0)}
    {@const down=ease(f,.12,.49)-ease(f,.56,.76)}
    <g opacity={1-ease(p,.84,.96)}><ChefKnife transform={`translate(${x} ${95+32*down}) rotate(-105) scale(.67) translate(48 22)`}/></g>
  {/if}
{/snippet}

{#snippet shredLeaves()}
  {@const cuts=14*part(p,.035,.94)}
  {@const k=Math.min(13,Math.floor(cuts))}
  {@const f=cuts-k}
  {@const sweep=part(f,.08,.76)}
  {@render board()}
  {#each [0,1] as row (row)}
    {#each leaves as cx (cx)}
      {@const cy=104+44*row}
      {@const hit=.08+.68*(cx+32-58)/222}
      {@const t=cuts-7*row}
      {@const done=Math.max(0,Math.min(7,Math.floor(t+1-hit)))}
      {@const y=-12+3*done}
      <g transform="translate({cx} {cy})">
        {#if done<7}<clipPath id="{id}-leaf-{row}-{cx}"><rect x="-34" y={y} width="68" height={25-3*done}/></clipPath><g clip-path="url(#{id}-leaf-{row}-{cx})">{@render limeLeaf()}</g>{/if}
        {#each [0,1,2,3,4,5,6,7] as j (j)}
          {#if j<done || done===7}
            {@const freed=ease(t,Math.min(6,j)+hit,Math.min(6,j)+hit+.11)}
            {@const dy=-1.65*(8-j)*freed}
            <clipPath id="{id}-ribbon-{row}-{cx}-{j}"><rect x="-34" y={-12+3*j} width="68" height={j===7?4:3}/></clipPath>
            <g transform="translate({(j%3-1)*6*freed} {dy}) rotate({(j%2?7:-7)*freed} 0 {-10.5+3*j})" clip-path="url(#{id}-ribbon-{row}-{cx}-{j})">{@render limeLeaf()}</g>
          {/if}
        {/each}
      </g>
    {/each}
  {/each}
  {#if p<.975}
    {@const back=ease(f,.79,1)}
    {@const cy=104+44*Math.floor(k/7)-12+3*(1+k%7)}
    <g opacity={1-ease(p,.94,.975)}><ChefKnife transform={`translate(${58+222*(sweep-back)} ${cy-18*Math.sin(back*Math.PI)}) scale(-.41 .41) translate(48 22)`}/></g>
  {/if}
{/snippet}

{#if step===1}{@render soak()}
{:else if step===2}<Split step={4} progress={.653*p}/>
{:else if step===3}{@render chopAromatics()}
{:else if step===4}{@render process()}
{:else if step===5 || step===6}{@render stalkWork(step===6)}
{:else if step===7}{@render shredLeaves()}
{:else if step===8}<Cube step={2} progress={p}/>{/if}
