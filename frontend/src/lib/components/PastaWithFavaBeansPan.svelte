<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { pistoOil, pistoBite } from './PistoPan.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bean, crumb } from './FavaFood.svelte';
  import { feta, seasoning } from './RoastedPumpkinWithFetaFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ribbon, noodles } from './PastaWithFavaBeansPasta.svelte';
  let { step, progress: p }: {step:number; progress:number} = $props();
  const id = $props.id();
  const counts = {garlic:18, pasta:noodles.length, bean:13, tomato:12, onion:18, salt:12, pepper:12, chili:8, feta:24};
  type Food = keyof typeof counts;
  const layers = (Object.keys(counts) as Food[]).map((kind,j) => ({
    kind, bits: (kind==='pasta'?noodles:sites(counts[kind])).map(s => {
      const a = kind==='pasta'?0:j*.92;
      return { kind, i:s.i, x:s.x*Math.cos(a)-s.y*Math.sin(a), y:s.y*Math.cos(a)+s.x*Math.sin(a), angle:s.angle, order:s.i/(counts[kind]-1) };
    }).sort((a,b)=>a.y-b.y)
  }));
  type Bit = typeof layers[number]['bits'][number];
  const addedAt:Record<Food,number> = {garlic:12,bean:13,pasta:14,tomato:14,onion:14,salt:15,pepper:15,chili:15,feta:16};
  const sizes:Record<Food,number> = {garlic:1.04,pasta:.88,bean:.86,tomato:.77,onion:.92,salt:1,pepper:1,chili:1.36,feta:.68};
  const addRange = {garlic:[.27,.70],bean:[.02,.58],pasta:[0,.37],tomato:[.35,.70],onion:[.67,.98]};
  type Addition = keyof typeof addRange;
  const spiceRange = {salt:[.01,.19],pepper:[.17,.35],chili:[.33,.53]};
  type Spice = keyof typeof spiceRange;
  const stir = $derived(step===12?part(p,.61,.97):step===13?part(p,.45,.97):0);
  const theta = $derived(Math.sin(stir*4*Math.PI)*.67);
  const toss = $derived(step===15?part(p,.53,.98):0);
  const flip = $derived(Math.sin(toss*4*Math.PI));
  const leap = $derived(Math.max(0,flip));
  const mixed = $derived(step>15?1:ease(toss,.08,.92));
  const oil = $derived(step===12?ease(p,.047,.21):1);
  const panPose = $derived(`translate(${146+9*flip} ${120-8*leap}) rotate(${-5*flip}) translate(-146 -120)`);
  const end = $derived(step===17?ease(p,.86,.995):0);
  const cheeseTime = $derived(6*part(p,.09,.82));
  const broken = $derived(Math.min(6,Math.floor(cheeseTime+.45)));
  const cheeseX = $derived(102+88*ease(p,.08,.85));
  const lastEdge = $derived(38-76*broken/6);

  function point(s:Bit) {
    const k=s.kind;
    const angle=theta+mixed*.76;
    const x=s.x*Math.cos(angle)-s.y*Math.sin(angle), y=s.y*Math.cos(angle)+s.x*Math.sin(angle);
    const baseX=k==='pasta'?54:k==='garlic'?62:75;
    const baseY=k==='pasta'?12:k==='garlic'?15:20;
    const initialX=k==='tomato'?32+s.x*28:k==='onion'?-34+s.x*25:s.x*baseX;
    const initialY=k==='tomato'?-5+s.y*9:k==='onion'?1+s.y*9:s.y*baseY;
    const blend=k==='tomato'||k==='onion'?mixed:1;
    return [146+mix(initialX,baseX*x,blend)+leap*(7+5*s.x),118+mix(initialY,baseY*y,blend)-(k==='feta'?4:k==='pasta'?0:2)-leap*(16+14*(1-s.y))];
  }
  function addTime(k:Addition){const r=addRange[k];return part(p,r[0],r[1]);}
  function lip(k:Addition){const from=addRange[k][0];return k==='pasta'||k==='bean'?128:128-164*(1-ease(p,from-.045,from+.035));}
  function lipY(k:Addition){return k==='pasta'?73:63;}
  function spiceTime(k:Spice){const r=spiceRange[k];return part(p,r[0],r[1]);}
  function spiceFall(s:Bit){return part(spiceTime(s.kind as Spice),.10+.42*s.order,.50+.42*s.order);}
  function origin(k:Spice){return k==='salt'?115:k==='pepper'?178:155;}
  function cheeseFall(s:Bit){
    const release=.09+.73*(Math.floor(s.i/4)+.55+(s.i%4)*.025)/6;
    return part(p,release,release+.13);
  }
  function foodPose(s:Bit,x:number,y:number){
    const k=s.kind;
    if(step===addedAt[k]){
      if(k in addRange){const key=k as Addition;return feedPose(addTime(key),lip(key),lipY(key),44,s.x,s.y,s.order,x,y);}
      if(k in spiceRange){const fall=spiceFall(s);return `translate(${mix(origin(k as Spice)+(s.i%3-1)*2,x,fall)} ${mix(63,y,fall*fall)})`;}
      if(k==='feta'){
        const group=Math.floor(s.i/4), contact=.09+.73*(group+.55)/6;
        const f=cheeseFall(s);
        return `translate(${mix(102+88*ease(contact,.08,.85)+(s.i%4-1.5)*1.6,x,f)} ${mix(65,y,f*f)})`;
      }
    }
    return `translate(${x} ${y})`;
  }
  function visible(s:Bit){
    if(step!==addedAt[s.kind]) return step>addedAt[s.kind];
    if(s.kind in spiceRange)return spiceFall(s)>0;
    if(s.kind==='feta')return cheeseFall(s)>0;
    const k=s.kind as Addition;
    return k==='bean'||k==='pasta'||p>=addRange[k][0]-.045;
  }
  function portionTime(side:number){return part(p,side<0?.02:.44,side<0?.45:.87);}
  function portionCenter(side:number,t:number){
    const travel=ease(t,.22,.74), spread=ease(t,.71,.86);
    return [mix(154+side*25,160+side*78,travel),mix(85,158-24*end,travel)-44*Math.sin(Math.PI*travel)-4*spread];
  }
  function served(s:Bit,x:number,y:number){
    const side=x<146?-1:1, t=portionTime(side), [cx,cy]=portionCenter(side,t);
    const close=ease(t,.14,.29), spread=ease(t,.61,.86), hold=close*(1-spread);
    const dx=x-146-side*(25/.72), dy=y-120;
    const sx=mix(dx*.72,dx*(.82+.13*end),spread)*(1-.78*hold);
    const sy=mix(dy*.72,dy*(.67+.12*end),spread)*(1-.60*hold)+7*hold;
    return `translate(${cx+sx} ${cy+sy}) rotate(${s.angle*.43+13*hold}) scale(${sizes[s.kind]*mix(.72,.79+.11*end,spread)*(1-.18*hold)} ${sizes[s.kind]*mix(.72,.79+.11*end,spread)*(1+.22*hold)})`;
  }
</script>

{#snippet food(s:Bit)}
  {#if s.kind==='pasta'}{@render ribbon(s.i)}
  {:else if s.kind==='bean'}{@render bean()}
  {:else if s.kind==='garlic'}{@render cutPiece('garlic',s.i)}
    <path d="m-2.2 .7 2 -.4 1.6 1.2 -3.1 .3Z" fill="#d2a75f" stroke="none" opacity={step===12?.7*ease(p,.64,.94):.7} />
  {:else if s.kind==='tomato'}{@render pistoBite('tomato')}
  {:else if s.kind==='onion'}{@render ring(s.i%4===0?0:1+s.i%2)}
  {:else if s.kind==='feta'}{@render crumb(s.i)}
  {:else}{@render seasoning(s.kind==='salt'?0:s.kind==='pepper'?1:2)}{/if}
{/snippet}

{#snippet donor(k:Addition)}
  {@const t=addTime(k)}
  {#if t<1 && (k==='pasta'||k==='bean'||p>=addRange[k][0]-.045)}
    <g transform={tipPose(Math.min(t,.81),lip(k),lipY(k),44,k==='pasta'?60:86)} opacity={1-ease(t,.81,1)}>
      {#if k==='pasta'}{@render colander()}{:else}{@render plate()}{/if}
    </g>
  {/if}
{/snippet}

{#snippet seasonTools()}
  {#each ['salt','pepper'] as k (k)}
    {@const t=spiceTime(k as Spice)}
    {#if t>0 && t<1}{@render salt(origin(k as Spice),63,t,k==='pepper')}{/if}
  {/each}
  {@const t=spiceTime('chili')}
  {#if t>0 && t<1}
    <g transform="translate(155 63) rotate({-21*ease(t,.02,.15)}) scale(.79)" opacity={ease(t,0,.10)-ease(t,.78,1)}>
      {@render spoon()}
      {#each [0,1,2,3,4,5,6,7] as i (i)}
        {#if t<.10+.42*i/7}<g transform="translate({i%4*3-5} {Math.floor(i/4)*3-2}) rotate({33*i}) scale(1.3)">{@render seasoning(2)}</g>{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet crumble()}
  {@const phase=cheeseTime-Math.min(5,Math.floor(cheeseTime))}
  {@const press=ease(phase,.07,.55)-ease(phase,.63,.94)}
  {@const leave=ease(p,.82,.96)}
  {#if leave<1}
    <g transform="translate({cheeseX+45*leave} 65) rotate(13)" opacity={1-leave}>
      <g transform="translate(-37 3) scale(.46 .34)">{@render plate()}</g>
      {#if broken<6}
        <g transform="scale(.73) translate({-lastEdge} -5)">
          <clipPath id="{id}-feta"><path d="M-42 -24 H{lastEdge} l-1 6 2 4 -2 4 2 5 -2 4 2 6 -1 11 H-42Z" /></clipPath>
          <g clip-path="url(#{id}-feta)">{@render feta()}</g>
        </g>
      {/if}
      <g transform="translate({-5+4*press} {-16+12*press}) rotate(-23) scale(.63)">{@render fork()}</g>
    </g>
  {/if}
{/snippet}

{#snippet stirSpoon()}
  {@const reach=ease(stir,0,.13)-ease(stir,.85,1)}
  {#if reach>0}
    {@const a=4*Math.PI*part(stir,.09,.92)}
    <g opacity={Math.min(1,3*reach)}><WoodenSpoon x={146+44*Math.cos(a)+28*(1-reach)} y={118+10*Math.sin(a)-56*(1-reach)} angle={26+14*Math.sin(a)} /></g>
  {/if}
{/snippet}

{#snippet portions()}
  <!-- Two independent loads: each half leaves the skillet just once and stays on its plate. -->
  {#if end<1}<g transform="translate({154-24*end} {85-19*end}) scale(.72) translate(-146 -120)" opacity={1-end}><Skillet /></g>{/if}
  {#each [-1,1] as side (side)}
    <g transform="translate({160+side*78} {158-24*end}) scale({.78+.10*end} {.94+.18*end})">{@render plate()}</g>
  {/each}
  {#each layers as layer (layer.kind)}
    {#each layer.bits as s (s.i)}
      {@const pos=point(s)}
      <g transform={served(s,pos[0],pos[1])}>{@render food(s)}</g>
    {/each}
  {/each}
  {#each [-1,1] as side (side)}
    {@const t=portionTime(side)}
    {#if t>0 && t<1}
      {@const center=portionCenter(side,t)}
      {@const dip=ease(t,.02,.16)-ease(t,.85,.98)}
      {@const gripped=ease(t,.13,.25)-ease(t,.75,.86)}
      <g transform="translate({center[0]+22*(1-dip)} {center[1]-2-24*(1-dip)}) scale(.84)" opacity={Math.min(1,4*dip)}>{@render tongs(1-gripped)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===17}{@render portions()}
{:else}
  {@render burner(146,175,step===12?.38+.15*oil:.53)}
  <g transform={panPose}>
    <Skillet />
    <g transform="translate({19-26*oil} 5)">{@render pistoOil(oil)}</g>
    {#if step===12}
      {@render donor('garlic')}{@render bubbles(p,146,119,55,12,.57*ease(p,.48,.84))}
    {:else if step===13}{@render donor('bean')}
    {:else if step===14}{@render donor('pasta')}{@render donor('tomato')}{@render donor('onion')}{/if}
    {#each layers as layer (layer.kind)}
      {#if step>=addedAt[layer.kind]}
        {#each layer.bits as s (s.i)}
          {#if visible(s)}
            {@const pos=point(s)}
            <g transform="{foodPose(s,pos[0],pos[1])} rotate({s.angle*.43+15*theta+leap*(15+10*s.y)}) scale({sizes[s.kind]})">{@render food(s)}</g>
          {/if}
        {/each}
      {/if}
    {/each}
  </g>
  {#if step===12}{@render oilBottle(p)}{/if}
  {#if step===12 || step===13}{@render stirSpoon()}{/if}
  {#if step===15}{@render seasonTools()}{/if}
  {#if step===16}{@render crumble()}{/if}
  <g opacity={step===12?.55*ease(p,.48,.85):.45}>{@render steam(170,97,p)}</g>
{/if}
