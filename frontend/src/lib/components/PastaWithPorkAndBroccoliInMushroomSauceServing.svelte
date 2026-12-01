<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { finishedPan, sauceColor } from './PastaWithPorkAndBroccoliInMushroomSaucePan.svelte';
  import { porkCube } from './PaprikaCreamPorkStewFood.svelte';
  import { crown } from './BroccoliCreamSoupFood.svelte';
  import { morsel } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';
  import { penne } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { part, ease, mix, spoon, sieve } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const plates = [{x:223,y:81,size:1.18},{x:170,y:153,size:1.48}];
  const foods = ['penne','pork','broccoli'] as const;
  type Food = typeof foods[number];
  type Bite = {x:number;y:number;angle:number};
  const servings: Record<Food,Bite[]> = {
    penne: sites(13).map(s=>({x:40*s.x,y:8*s.y,angle:s.angle})),
    pork: [{x:-29,y:1,angle:12},{x:-9,y:-4,angle:-11},{x:19,y:-3,angle:18},{x:30,y:3,angle:9},{x:0,y:5,angle:-8}],
    broccoli: [{x:-22,y:-6,angle:-23},{x:9,y:-7,angle:21},{x:17,y:6,angle:33}]
  };
  const ladleTimes = (j:number) => part(p,j*.48,.48+j*.48);
  const coat = (j:number) => step===18?ease(ladleTimes(j),.65,.86):0;
</script>

{#snippet dish(b:number)}
  {@const d=plates[b]}
  {@const wet=coat(b)}
  <g transform="translate({d.x} {d.y}) scale({d.size})">
    {@render plate()}
    {#if wet>0}<g transform="translate(-5 0) scale({wet})" stroke-width=".9">
      <path d="M-44 1 Q-44 -5 -35 -6 Q-25 -12 -15 -10 Q-6 -15 5 -11 Q20 -13 29 -6 Q48 -5 47 2 Q41 9 25 8 Q15 15 0 11 Q-18 15 -27 8 Q-42 9 -44 1Z" fill={sauceColor} stroke="#bb9975" />
      <path d="M-37 3 q4 2 10 2 m44 3 8 -2" fill="none" stroke="#f1dcc1" stroke-width="1.5" />
    </g>{/if}
  </g>
{/snippet}

{#snippet bite(kind:Food,wet:number)}
  {#if kind==='penne'}{@render penne(1)}
  {:else if kind==='pork'}{@render porkCube(1,wet)}
  {:else}{@render crown()}{/if}
{/snippet}

{#snippet portions(kind:Food,k:number)}
  {@const t=step===18?1:part(p,k/3,(k+1)/3)}
  {@const enter=k===0?1:ease(t,0,.095)}
  {@const leave=ease(t,.91,.995)}
  {@const sx=75-148*(1-enter+leave)}
  {@const sy=77}
  {#if enter>0 && leave<1}
    <g transform="translate({sx} {sy}) scale(.79)">{#if kind==='pork'}{@render plate()}{:else}{@render sieve()}{/if}</g>
  {/if}
  {#if k===0 || t>0}
    {#each plates as d,j (d.x)}
      {@const u=part(t,.085+j*.42,.51+j*.42)}
      {@const reach=ease(u,.01,.15)}
      {@const scoop=ease(u,.14,.23)}
      {@const carry=ease(u,.23,.67)}
      {@const release=ease(u,.67,.87)}
      {@const retreat=ease(u,.86,1)}
      {@const x=mix(sx+(j?18:-17),d.x,carry)}
      {@const y=mix(sy+(j?2:-2),d.y-3,carry)-12*Math.sin(Math.PI*carry)-8*carry*(1-release)}
      {@const s=mix(.70,d.size,carry)}
      {#if u>0 && u<1}
        <g transform="translate({x+13*(1-reach)-14*retreat} {y+1-16*(1-reach)-22*retreat}) rotate({12+24*release}) scale({.94+.23*carry})" opacity={reach*(1-retreat)}>{@render spoon()}</g>
      {/if}
      {#each servings[kind] as f (f)}
        {@const cluster=mix(.52,.26,scoop)*(1-release)+release}
        {@const pieceSize=kind==='penne'?.69:kind==='pork'?.55:.45}
        <g transform="translate({x+s*cluster*f.x*(j?-1:1)} {y+s*cluster*f.y}) rotate({f.angle*(j?-1:1)+8*Math.sin(carry*Math.PI)}) scale({pieceSize*s})">
          {@render bite(kind,coat(j))}
        </g>
      {/each}
    {/each}
  {/if}
{/snippet}

{#snippet spoonSauce(j:number)}
  {@const t=ladleTimes(j)}
  {@const d=plates[j]}
  {@const dip=ease(t,.02,.16)}
  {@const fill=ease(t,.16,.24)}
  {@const carry=ease(t,.245,.57)}
  {@const angle=10+32*ease(t,.57,.72)}
  {@const spent=ease(t,.59,.79)}
  {@const leave=ease(t,.85,.98)}
  {@const lx=mix(79,d.x-18,carry)-12*leave}
  {@const ly=mix(76,d.y-28,carry)-12*(1-dip)-10*Math.sin(Math.PI*carry)-16*leave}
  {@const lipX=lx+12.5*Math.cos(angle*Math.PI/180)}
  {@const lipY=ly+12.5*Math.sin(angle*Math.PI/180)}
  {#if t>0 && t<1}
    <g transform="translate({lx} {ly}) rotate({angle}) scale(-1.06 1.06) translate(11 1)" opacity={ease(t,0,.06)*(1-leave)}>
      <KitchenLadle full={fill*(1-spent)} liquid={sauceColor} />
    </g>
    {@const head=part(t,.60,.65)}
    {@const tail=part(t,.79,.84)}
    {#if head>tail}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+6} {d.x-5*d.size} {d.y}" fill="none" stroke={sauceColor} stroke-width="5.1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
  {/if}
  {#each [-13,4,23] as dx,i (dx)}
    {@const fall=part(t,.608+i*.045,.72+i*.045)}
    {@const scale=mix(.35,.68*d.size,fall)}
    {#if fill>0}
      <g transform="translate({mix(lx-4+i*3,d.x+dx*d.size,fall)} {mix(ly-1,d.y+(-2+i%2*4)*d.size,fall*fall)}) rotate({-18+i*19}) scale({scale*fill})">
        {@render morsel('mushroom',i,1)}
      </g>
    {/if}
  {/each}
{/snippet}

{#if step===18}
  {@const used=ease(ladleTimes(0),.16,.24)+ease(ladleTimes(1),.16,.24)}
  <g transform="translate(73 77) scale(.57) translate(-146 -120)">{@render finishedPan(1-.13*used)}</g>
{/if}
{#each plates as d,i (d.x)}{@render dish(i)}{/each}
{#each foods as kind,k (kind)}{@render portions(kind,k)}{/each}
{#if step===18}
  {#each plates as d,j (d.x)}
    {@render spoonSauce(j)}
    <g transform="translate({d.x} {d.y-19*d.size})">{@render steam(p,.48*coat(j))}</g>
  {/each}
{/if}
