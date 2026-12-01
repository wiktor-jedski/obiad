<svelte:options namespace="svg" />
<script module lang="ts">
  import { omelette, sites } from './ProvencalOmeletteCakeFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { rocket } from './PotatoSaladFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { shavings } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import ChefKnife from './ChefKnife.svelte';
  export { finishedCake };
  const radius=89, depth=26, height=46;
  const strata=[0,1,2,3,4,5];
  const leaves=[[-50,-3,-12],[-20,-9,21],[14,-12,-36],[46,-5,18],[-34,10,26],[4,6,-24],[35,9,38]];
  const curls=sites.slice(8,23);
  const ends=[-180,-120,-60,0,60,120];
  const cuts=[0,60,120];
  const cutOrder=[-120,-180,-60,120,0,60];
  const ribbons='M-53 4Q-40 -8-25 1T3 2T31 0T54 -3';
  const point=(d:number)=>[radius*Math.cos(d*Math.PI/180),depth*Math.sin(d*Math.PI/180)];
  const color=(i:number)=>i%2?'#d7b16b':'#da9460';
  const strips=ends.map(a=>{
    const [x,y]=point(a),[u,v]=point(a+60);
    return {a,top:`M0 0L${x} ${y}A89 26 0 0 1 ${u} ${v}Z`,side:`M${x} ${y}A89 26 0 0 1 ${u} ${v}v46A89 26 0 0 0 ${x} ${y+46}Z`};
  });
  function offset(angle:number,t:number) {
    let x=0,y=0;
    for (let i=0;i<cuts.length;i++) {
      const a=cuts[i]*Math.PI/180;
      const side=Math.sign(Math.sin((angle+30-cuts[i])*Math.PI/180));
      const d=ease(t-i,.73,.96)*2.1;
      x-=side*Math.sin(a)*d; y+=side*Math.cos(a)*d*.68;
    }
    return [x,y];
  }
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet sides()}
  {#each strata as i (i)}
    {@const y=i*8}
    <path d="M-89 {y}a89 26 0 0 0 178 0v6a89 26 0 0 1-178 0Z" fill={color(i)} stroke={i%2?'#b59862':'#bc7f51'} stroke-width=".7"/>
    {#each [-73,-55,-28,1,26,54,76] as x,j (x)}
      {@const u=x+(i%2?3:-2)}
      <path d="M{u} {y+2.6+26*Math.sqrt(1-(u/89)**2)}l3.8 {.5*(j%3-1)}" stroke={i%2?'#82905b':'#b9593b'} stroke-width="2.2"/>
    {/each}
    {#if i<5}<path d="M-89 {y+6}a89 26 0 0 0 178 0v2.1a89 26 0 0 1-178 0Z" fill="#fff0cf" stroke="none"/>{/if}
  {/each}
{/snippet}

{#snippet face()}
  <ellipse rx="89" ry="26" fill="#dfae61" stroke="#b98748" stroke-width="1.7"/>
  <g transform="scale(.976 .89)">{@render omelette(true,1,.86)}</g>
{/snippet}

{#snippet finishedCake()}{@render sides()}{@render face()}{/snippet}

{#snippet toppings(t:number,tools:boolean)}
  {@const feed=1-ease(t,.47,.59)}
  {#if tools && feed>0}
    {#each [-1,1] as side (side)}<g opacity={feed} transform="translate({side*(64+36*(1-feed))} {-57-22*(1-feed)}) rotate({-side*11*ease(t,.035,.16)}) scale(.57 .69)">{@render plate()}</g>{/each}
  {/if}
  {#each leaves as leaf,i (leaf)}
    {@const d=ease(t,.04+i*.028,.20+i*.028)}
    <g transform="translate({mix(-64+(i%4-1.5)*15,leaf[0],d)} {mix(-58+Math.floor(i/4)*4,leaf[1],d*d)}) rotate({leaf[2]-22*(1-d)}) scale(.68 .54)">{@render rocket()}</g>
  {/each}
  {#each curls as s,j (s.i)}
    {@const d=ease(t,.28+j*.011,.40+j*.011)}
    <g transform="translate({mix(64+30*s.x,65*s.x,d)} {mix(-58+6*s.y,18*s.y,d*d)}) rotate({s.angle*.58}) scale(1.13)">{@render shavings(j)}</g>
  {/each}
  {@const oil=part(t,.54,.79)*.3}
  {@const drizzle=ease(oil,.049,.186)}
  {#if drizzle>0}<path d={ribbons} pathLength="1" stroke-dasharray="{drizzle} 2" fill="none" stroke="#d5a944" stroke-width="2.1"/><path d={ribbons} pathLength="1" stroke-dasharray="{drizzle} 2" fill="none" stroke="#f1d077" stroke-width=".75"/>{/if}
  {#if tools && t>.54 && t<.79}<g transform="translate({-53+107*drizzle} {4-6*Math.sin(drizzle*Math.PI*4)}) scale(.77) translate(-159 -120)" opacity={ease(t,.54,.56)}>{@render oilBottle(oil)}</g>{/if}
  {@render mill(part(t,.78,.97),10,-42,0,58)}
  {#each sites.slice(10,31) as s,j (s.i)}{#if t>.81+.006*j}<circle cx={66*s.x} cy={18*s.y} r=".93" fill="#4c4031" stroke="none"/>{/if}{/each}
{/snippet}

{#snippet crumbFace(angle:number,shade:boolean)}
  {@const xy=point(angle)}
  {#each strata as i (i)}
    {@const y=i*8}
    <path d="M0 {y}l{xy[0]} {xy[1]}v6L0 {y+6}Z" fill={shade?(i%2?'#b9a366':'#ca8d5b'):color(i)} stroke="none"/>
    {#each [.26,.57,.84] as u,j (u)}<ellipse cx={xy[0]*(u-.04*(i%2))} cy={y+2.8+xy[1]*(u-.04*(i%2))} rx={1.6+.7*(j%2)} ry="1.25" fill={i%2?'#839154':'#b55335'} stroke="none"/>{/each}
    {#if i<5}<path d="M0 {y+6}l{xy[0]} {xy[1]}v2.2L0 {y+8.2}Z" fill={shade?'#e1d3ac':'#f9ebce'} stroke="none"/>{/if}
  {/each}
{/snippet}

{#snippet slice(a:number,opened:boolean)}
  {#if opened && Math.cos(a*Math.PI/180)<0}{@render crumbFace(a,true)}{/if}
  {#if opened && Math.cos((a+60)*Math.PI/180)>0}{@render crumbFace(a+60,false)}{/if}
  {#if a>=0}<use href="#{id}-sideArt" clip-path="url(#{id}-wall{a})"/>{/if}
  <use href="#{id}-topArt" clip-path="url(#{id}-sector{a})"/>
{/snippet}

{#snippet serving()}
  {@const time=3*part(p,.035,.75)}
  {@const i=Math.min(2,Math.floor(time))}
  {@const f=time-i}
  {@const camera=ease(p,.75,.91)}
  {@const carry=ease(p,.81,.98)}
  {@const scale=1-.17*camera}
  <defs>
    <g id="{id}-topArt">{@render face()}{@render toppings(1,false)}</g>
    <g id="{id}-sideArt">{@render sides()}</g>
    {#each strips as s (s.a)}<clipPath id="{id}-sector{s.a}"><path d={s.top}/></clipPath><clipPath id="{id}-wall{s.a}"><path d={s.side}/></clipPath>{/each}
  </defs>
  <g transform="translate({158-51*camera} {99+4*camera}) scale({scale})">
    <g transform="translate(0 46) scale(1.38 1.76)">{@render plate()}</g>
    {#if camera>0}<g transform="translate({262-83*camera} 65) scale(.83 .98)" opacity={camera}>{@render plate()}</g>{/if}
    {#if time<.73}<use href="#{id}-sideArt"/><use href="#{id}-topArt"/>{:else}
      {#each cutOrder as a (a)}
        {@const delta=offset(a,time)}
        {#if a!==0 || !carry}<g transform="translate({delta[0]} {delta[1]})">{@render slice(a,true)}</g>{/if}
      {/each}
    {/if}
    {#if p<=.77}
      {@const draw=ease(f,.11,.73)}
      {@const xy=point(cuts[i])}
      {@const x=mix(-xy[0],xy[0],draw)}
      {@const y=mix(-xy[1],xy[1],draw)}
      {#if draw>0 && draw<1}<path d="M{-xy[0]} {-xy[1]}L{x} {y}" stroke="#88683c" stroke-width="1.4" fill="none"/>{/if}
      <g opacity={1-ease(p,.74,.77)}><ChefKnife transform="translate({x} {y-24*(1-ease(f,.02,.12))-38*ease(f,.75,.96)}) rotate({-37+8*i}) scale(.73) translate(48 22)"/></g>
    {/if}
    {#if carry>0}
      {@const delta=offset(0,time)}
      <g transform="translate({mix(delta[0],126,carry)} {mix(delta[1],14,carry)-32*Math.sin(Math.PI*carry)})">
        {#if carry<1}<g transform="translate(46 51) scale(.83)" opacity={Math.min(1,8*carry,8*(1-carry))}>{@render spatula()}</g>{/if}
        {@render slice(0,true)}
      </g>
    {/if}
  </g>
{/snippet}

{#if step===29}
  <g transform="translate(158 99)"><g transform="translate(0 46) scale(1.38 1.76)">{@render plate()}</g>{@render finishedCake()}{@render toppings(p,true)}</g>
{:else if step===30}{@render serving()}{/if}
