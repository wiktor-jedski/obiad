<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { soupBowl } from './PrawnFennelBisqueFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { grain } from './VietnameseChickenSaladFood.svelte';
  import { ring } from './KoshariFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { food, saladBowl, nests, prawns, greens, herbs, toppings, type Bite } from './PrawnNoodleSaladWithCrispyShallotsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const pi=Math.PI;
  const sets=[prawns,greens.filter(b=>b.kind!=='cucumber'),greens.filter(b=>b.kind==='cucumber'),herbs];
  const batches=sets.flatMap((set,batch)=>set.map((b,i)=>({b,batch,order:i/(set.length-1)})));
  const ingredients=[...nests,...toppings];
  const garnishes=[sites(17),sites(27)];
  const dressingBits=sites(10);
  const cx=166,cy=124;
  function finalX(b:Bite){return -.86*b.x;}
  function finalY(b:Bite){return b.y*.87+2.6*Math.sin(b.i*1.7);}
  function finalAngle(b:Bite){return b.angle+17*Math.cos(b.i*1.8);}
</script>

{#snippet base()}
  <g transform="translate({cx} 128) scale(1.45 .99)">{@render saladBowl()}</g>
{/snippet}
{#snippet addIngredients()}
  {@const time=4*part(p,.035,.97)}
  {@render base()}
  {#each nests as b (b.key)}<g transform="translate({cx+b.x} {cy+b.y}) rotate({b.angle}) scale({b.size})">{@render food(b)}</g>{/each}
  {#each sets as set,h (set)}
    {@const f=part(time-h)}
    {#if time>=h && f<1}<g transform={tipPose(f,138,69,46,86)} opacity={h?ease(f,0,.065):1}>{@render plate()}</g>{/if}
  {/each}
  {#each batches as item (item.b.key)}
    {@const b=item.b}
    {@const f=part(time-item.batch)}
    {@const at=.24+.36*item.order}
    {@const fall=ease(f,at,at+.19)}
    {#if time>=item.batch}<g transform="{feedPose(f,138,69,46,b.x/75,b.y/18,item.order,cx+b.x,cy+b.y)} rotate({b.angle+21*(1-fall)*ease(f,.04,.22)}) scale({b.size*mix(.73,1,fall)})" opacity={item.batch?ease(f,0,.065):1}>{@render food(b)}</g>{/if}
  {/each}
{/snippet}

{#snippet dressedBowl(left:number)}
  {@render soupBowl(left,'#b89956')}
  {#if left>0}{#each dressingBits as b (b.i)}<ellipse cx={44*b.x*Math.sqrt(left)} cy={8*b.y*Math.sqrt(left)} rx="1.7" ry=".8" fill="#ebdbb0" stroke="none" opacity={left}/>{/each}{/if}
{/snippet}
{#snippet dressAndToss()}
  {@const pour=part(p,.02,.43)}
  {@const tip=ease(pour,.07,.29)-ease(pour,.73,.90)}
  {@const gone=ease(pour,.78,1)}
  {@const drizzle=ease(pour,.245,.70)}
  {@const lip=202-47*drizzle}
  {@const turn=2*part(p,.44,.965)}
  {@const k=Math.min(1,Math.floor(turn))}
  {@const f=turn-k}
  {@const inBowl=ease(f,.01,.13)-ease(f,.86,1)}
  {@const act=ease(f,.15,.79)}
  {@const side=k?1:-1}
  {@render base()}
  {#each ingredients as b (b.key)}
    {@const sideTime=part(turn-(b.x<0?0:1))}
    {@const fold=ease(sideTime,.15,.79)}
    {@const lift=Math.sin(fold*pi)}
    {@const grip=ease(sideTime,.1,.24)-ease(sideTime,.70,.84)}
    {@const side=b.x<0?-1:1}
    {@const x=mix(b.x,finalX(b),fold)}
    {@const y=mix(b.y,finalY(b),fold)}
    {@const coat=mix(ease(drizzle,(.5-b.x/200)*.72,(.5-b.x/200)*.72+.30)*.24,1,fold)}
    <g transform="translate({cx+mix(x,side*38*(1-2*fold),.4*grip)} {cy+y*(1-.4*grip)-(21+(b.i%4)*3)*lift}) rotate({mix(b.angle,finalAngle(b),fold)+side*19*lift}) scale({b.size})">{@render food(b,coat)}</g>
  {/each}
  {#if drizzle>0 && turn<2}
    <g fill="none" stroke="#c6a363" opacity={(1-ease(turn,.04,1.77))*.89} stroke-width="2.7">
      <path d="M202 123q-5 4 -10 1t-11 0q-5 2 -12 -1t-14 3" pathLength="1" stroke-dasharray="{drizzle} 2"/>
      <path d="M196 128q-5 2 -10 .5t-10 -.2" pathLength="1" stroke-dasharray="{drizzle} 2"/>
    </g>
  {/if}
  {#if pour<1}
    {@render stream(lip,69,lip,124,'#bb974f',4.6,ease(pour,.23,.31)-ease(pour,.68,.76))}
    <g transform="translate({lip+90*gone} {69-29*gone}) rotate({-46*tip}) scale(.61) translate(68 0)" opacity={1-gone}>{@render dressedBowl(1-drizzle)}</g>
  {/if}
  {#if turn>0 && turn<2}
    <g transform="translate({cx+side*38*(1-2*act)} {cy-1-26*Math.sin(act*pi)-27*(1-inBowl)}) rotate({side*(-9+23*act)}) scale(.94)" opacity={inBowl}>{@render tongs(1-(ease(f,.08,.23)-ease(f,.72,.84)))}</g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const frame=ease(p,0,.115)}
  {@const transfer=2*part(p,.12,.48)}
  {@const n=Math.min(1,Math.floor(transfer))}
  {@const f=transfer-n}
  {@const focus=ease(p,.48,.60)}
  {@const bx=mix(cx,77,frame)}
  {@const by=mix(128,97,frame)}
  {@const bxScale=mix(1.45,.90,frame)}
  {@const sx=218-57*focus}
  {@const sy=mix(141,128,focus)}
  {@const scale=mix(.96,1.46,focus)}
  {@const garnish=2*part(p,.602,.954)}
  {#if focus<1}<g opacity={1-focus} transform="translate({bx} {by}) scale({bxScale} {mix(.99,.78,frame)})">{@render saladBowl()}</g>{/if}
  {#if frame>0}<g opacity={frame} transform="translate({sx} {sy}) scale({scale} {scale*1.45})">{@render plate()}</g>{/if}
  {#each ingredients as b (b.key)}
    {@const h=finalX(b)<0?0:1}
    {@const t=part(transfer-h)}
    {@const grasp=ease(t,.11,.25)-ease(t,.78,.92)}
    {@const carry=ease(t,.27,.76)}
    {@const from=finalX(b)*mix(1,.57,frame)}
    {@const tx=sx+finalX(b)*scale*.86}
    {@const x=mix(bx+mix(from,(h?16:-16),grasp*.71),mix(tx,sx+(h?13:-13),grasp*.72),carry)}
    {@const y=mix(by-4+finalY(b)*mix(1,.64,frame)*(1-.55*grasp),sy-4+finalY(b)*scale*(1-.55*grasp),carry)}
    <g transform="translate({x} {y-34*Math.sin(pi*carry)}) rotate({finalAngle(b)+16*Math.sin(pi*carry)}) scale({b.size*mix(mix(1,.65,frame),.84*scale,carry)})">{@render food(b,1)}</g>
  {/each}
  {#if transfer>0 && transfer<2}
    {@const carry=ease(f,.27,.76)}
    {@const down=ease(f,0,.13)-ease(f,.85,1)}
    <g transform="translate({mix(bx+(n?16:-16),sx+(n?13:-13),carry)} {mix(by-4,sy-4,carry)-34*Math.sin(pi*carry)-21*(1-down)}) scale(.77)" opacity={down}>{@render tongs(1-(ease(f,.12,.26)-ease(f,.76,.88)))}</g>
  {/if}
  {#if p>=.60}
    {#each garnishes as pieces,h (pieces)}
      {@const t=part(garnish-h)}
      {@const x=h?193:142}
      {#if garnish>=h}
        {#if t<1}<g transform={tipPose(t,x,69,34,71)} opacity={ease(t,0,.055)}>{@render bowl()}</g>{/if}
        {#each pieces as b (b.i)}
          {@const tx=sx+scale*55*(h?-b.x:b.x)}
          {@const ty=sy-4+scale*11.8*(h?-b.y:b.y)}
          {@const at=.24+.36*b.i/(pieces.length-1)}
          {@const drop=ease(t,at,at+.19)}
          <g transform="{feedPose(t,x,69,34,b.x,b.y,b.i/(pieces.length-1),tx,ty)} rotate({b.angle*.64+drop*(b.i%2?25:-19)}) scale({mix(h?.59:.40,h?.84:.56,drop)})" opacity={ease(t,0,.055)}>
            {#if h}{@render grain(b.i)}{:else}{@render ring(b.i,1,.65)}{/if}
          </g>
        {/each}
      {/if}
    {/each}
  {/if}
{/snippet}

{#if step===15}{@render addIngredients()}
{:else if step===16}{@render dressAndToss()}
{:else if step===18}{@render serve()}{/if}
