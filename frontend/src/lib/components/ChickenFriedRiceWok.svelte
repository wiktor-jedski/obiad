<svelte:options namespace="svg" />
<script lang="ts">
  import { burner,wok } from './KitchenWok.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { feeder,transfer,retreat,dishTilt } from './PotatoSaladFood.svelte';
  import { timer } from './PadThai.svelte';
  import { oilBottle,steam } from './ChickenCouscousTools.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { additions,grains,eggs,chicken,greens,peas,carrot,onion,whites,aromatic,piece,stirrer,riceBase,drizzle,orbit,bedY,type Kind } from './ChickenFriedRiceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const starts:Partial<Record<Kind,number>>={onion:14,aromatic:15,carrot:16,pea:17,white:19,chicken:21,egg:21,green:21};
  const counts:Partial<Record<Kind,number>>={onion:onion.length,aromatic:aromatic.length,carrot:carrot.length,pea:peas.length,white:whites.length,chicken:chicken.length,egg:eggs.length,green:greens.length};
  const incoming:Partial<Record<number,Kind[]>>={14:['onion'],15:['aromatic'],16:['carrot'],17:['pea'],19:['white'],21:['chicken','egg','green']};
  const clock:Partial<Record<number,string>>={14:'1 min',15:'30 s',16:'2 min',21:'1–2 min'};
  const stirStarts:Record<number,number>={14:.53,15:.37,16:.37,17:.54,18:.32,19:.41,20:.57,21:.61};
  const clumps=[-46,0,47];
  const packets=clumps.map((x,j)=>({x,j,items:grains.filter(s=>(s.x < -24?0:s.x<24?1:2)===j)}));
  const stir=$derived(part(p,stirStarts[step],.98));
  const swing=$derived(Math.sin(part(stir,step===18?.57:.09,.89)*Math.PI*4)*Math.sin(Math.PI*part(stir,step===18?.57:.09,.89)));
  const browned=$derived(step>20?1:step===20?ease(p,.61,.90):0);
  const riceLevel=$derived(step===18?ease(p,.39,.73):+(step>18));
  function input(k:Kind){
    if(starts[k]!==step)return 1;
    if(step===14)return (p-.22)/.36;
    if(step===21)return k==='chicken'?p/.247:k==='egg'?(p-.246)/.214:(p-.46)/.22;
    return p/(step===19?.295:.41);
  }
  function pressed(j:number){return step===18?ease(p,.39+j*.095,.49+j*.095):1;}
</script>

{#snippet donors()}
  {#each incoming[step]??[] as k (k)}
    {@const t=input(k)}
    {#if t>=0&&t<1}
      {#if k==='egg'||k==='chicken'}
        <g transform="translate({125-174*retreat(t)} {67-20*retreat(t)}) rotate({dishTilt(t)}) scale(.45 .52) translate(-86 0)">{@render plate()}</g>
      {:else}{@render feeder(t)}{/if}
    {/if}
  {/each}
{/snippet}
{#snippet food(toppings:boolean)}
  {#each additions as s (s.kind+s.i)}
    {#if (starts[s.kind]??99)<=step}
      {@const t=input(s.kind)}
      {@const back=step>=18 && s.i%4===0 && (starts[s.kind]??99)<18}
      {#if t>=0 && (!toppings)===back}
        {@const a=swing*(.40+.035*(s.i%4))}
        {@const at=orbit(s.x,s.y,a)}
        {@const y=at.y+(bedY(s)-s.y)*riceLevel}
        {@const size=s.size*mix(1,s.kind==='chicken'?.83:s.kind==='egg'?.85:.86,riceLevel)}
        {@const x=144+at.x}
        <g transform={t<1?transfer(t,s.i,counts[s.kind]??1,x,120+y,s.angle+swing*13,size):`translate(${x} ${120+y}) rotate(${s.angle+swing*13}) scale(${size})`}>
          {@render piece(s.kind,s.i,s.kind==='onion'&&step===14?ease(p,.56,.94):1)}
        </g>
      {/if}
    {/if}
  {/each}
{/snippet}
{#snippet rice()}
  {@const load=step===18?part(p,0,.37):1}
  {@const unified=step===18?ease(p,.48,.74):1}
  {#if load<1}{@render feeder(load)}{/if}
  {#if unified>0}<g transform="translate(144 117)" opacity={unified}>{@render riceBase(browned)}</g>{/if}
  {#each packets as g (g.j)}
    {@const pressedNow=pressed(g.j)}
    {@const tight=1-pressedNow}
    {@const baseX=144+g.x}
    {@const baseY=117-(g.j===1?5:0)}
    <g transform={load<1?transfer(load,g.j,3,baseX,baseY,0,1):`translate(${baseX} ${baseY})`}>
      {#if tight>0}<g opacity={tight} transform="scale({.289+.065*pressedNow} {.48-.19*pressedNow})">{@render riceBase(0)}</g>{/if}
      {#each g.items as s (s.i)}
        {@const sticky=step===19 && s.x < -34 && Math.abs(s.y)<10}
        {@const a=swing*(.37+(s.i%4)*.03)*(sticky?ease(p,.62,.76):1)}
        {@const at=orbit(s.x,s.y,a)}
        {@const soy=step===20?Math.max(browned,.77*ease(p,.10+.16*(s.x+76)/152,.15+.16*(s.x+76)/152)*(1-ease(Math.abs(s.y+3),2,8))):browned}
        <g transform="translate({mix((s.x-g.x)*.59,at.x-g.x,pressedNow)} {mix(s.y*.49-3,at.y+(bedY(s)-s.y)+120-baseY,pressedNow)}) rotate({s.angle+swing*16})"><g transform="scale({.87+.13*pressedNow})">{@render piece('rice',s.i,1,soy)}</g></g>
      {/each}
    </g>
  {/each}
{/snippet}
{#snippet condiments()}
  {#if step===17&&p>=.30}<g opacity={1-ease(p,.58,.72)}>{@render powder((p-.30)/.29,160,119,'#fff9e9',true)}</g>
  {:else if step===19}
    {#if p>=.21}<g opacity={1-ease(p,.51,.65)}>{@render powder((p-.21)/.29,159,113,'#895432',true)}</g>{/if}
    {#if p>=.54&&p<.74}<g transform="translate(0 41) scale(.635)">{@render oilBottle((p-.54)/.20*.31)}</g>{/if}
  {:else if step===20}
    {#if p<.35}{@render drizzle(p/.35,100,111,'#683c2a',78)}{/if}
    {#if p>=.32&&p<.61}{@render drizzle((p-.32)/.29,182,117,'#c49342',-44)}{/if}
    {@const soy=ease(p,.086,.25)}
    {@const oil=ease(p,.39,.53)}
    <g opacity={1-ease(p,.59,.79)} fill="none">
      {#if soy>0}<path d="M103 111 q17 1 32 -.8 t46 1.1" pathLength="1" stroke-dasharray="{soy} 1" stroke="#845033" stroke-width="2.5"/>{/if}
      {#if oil>0}<path d="M185 117 q-12 1 -21 .7 t-24 -.6" pathLength="1" stroke-dasharray="{oil} 1" stroke="#e9b964" stroke-width="2"/>{/if}
    </g>
  {/if}
{/snippet}

{@render burner(step===14?.81*ease(p,0,.09):.81)}
<g transform="translate(144 120)">{@render wok(step===14?.17+.83*ease(p,.035,.16):1)}</g>
{#if step===14&&p<.24}{@render oilBottle(p/.24*.31)}{/if}
{@render donors()}
{@render food(false)}
{#if step>=18}{@render rice()}{/if}
{@render food(true)}
{@render condiments()}
{#if step===18&&p>.335&&p<.705}
  {@const t=part(p,.335,.705)*3}
  {@const j=Math.min(2,Math.floor(t))}
  {@const f=t-j}
  {@const contact=ease(f,.04,.45)-ease(f,.59,.95)}
  <g opacity={ease(p,.335,.36)-ease(p,.686,.705)}>{@render stirrer(.5,144+mix(clumps[j],clumps[Math.min(2,j+1)],ease(f,.74,1)),105+11*contact,14-15*contact)}</g>
{:else}
  {@const use=step===18?part(p,.705,.98):stir}
  {@render stirrer(use,147+46*swing,116+6*Math.cos(use*Math.PI*4),15*swing)}
{/if}
{#if clock[step]&&stir>0}<g opacity={ease(stir,0,.15)}>{@render timer(clock[step]??'',part(stir,.1,.94))}</g>{/if}
{#if step===21&&p>.69}<g opacity={.55*ease(p,.69,.88)}>{@render steam(141,94,p)}</g>{/if}
