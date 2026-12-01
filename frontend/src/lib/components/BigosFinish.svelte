<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { vessel, surface, food, morsel, gravy, dx, dy } from './BigosFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const samples=food.filter(s=>s.i%3===0 && (s.kind!=='spice'||s.i===0));
  const src=[87,69];
  const trays=[[84,147],[224,139]];
</script>

{#snippet portion(fill:number, high=0)}
  {#if fill>0}
    <g transform="scale({Math.sqrt(fill)} {Math.sqrt(fill)})">
      <path d="M-54 1 Q-53 -5 -44 -7 Q-36 {-13-3*high} -24 {-12-4*high} Q-11 {-18-7*high} 3 {-15-6*high} Q17 {-18-8*high} 31 {-11-4*high} Q48 -9 52 -4 Q59 3 47 7 Q35 14 12 13 Q-15 17 -38 11 Q-55 8 -54 1Z" fill="#936442" stroke="#75543a" stroke-width="1.3" />
      {#each samples as s (s.key)}<g transform="translate({dx(s)*.90} {dy(s)-high*5*(1-s.x*s.x)}) rotate({s.angle*.72}) scale(.97)">{@render morsel(s,1,1)}</g>{/each}
    </g>
  {/if}
{/snippet}
{#snippet tub(fill:number,seal:number)}
  <path d="M-59 -1 L-53 16 Q-52 20 -46 20 H45 Q51 20 53 16 L59 -1Z" fill="#99b8b8" stroke="#557b80" />
  <path d="M-45 -14 Q-41 -17 -34 -17 H36 Q43 -17 47 -13 L59 -1 Q61 4 54 6 H-53 Q-61 5 -59 0Z" fill="#cadbd7" stroke="#60858a" />
  <path d="M-44 12 h26 m4 0 h7" fill="none" stroke="#d7e4df" />
  <g transform="scale(.97 .71)">{@render portion(fill)}</g>
  {#if seal>0}<g transform="translate(0 {-25*(1-seal)})" opacity={Math.min(1,seal*4)}>
    <path d="M-46 -15 Q-41 -18 -34 -18 H36 Q43 -18 48 -14 L60 -1 Q63 5 55 7 H-54 Q-62 6 -60 -1Z" fill="#d4e5e0" fill-opacity=".54" stroke="#688f93" stroke-width="2.3" />
    <path d="M-60 2 Q-61 7 -54 8 H55 Q61 8 61 2" fill="none" stroke="#60858a" stroke-width="2.5" />
  </g>{/if}
{/snippet}
{#snippet dayCard(n:number, fold=0)}
  <g transform="translate(49 41)" stroke="#806f59" stroke-width="1.45">
    <rect x="-19" y="-15" width="38" height="33" rx="3" fill="#d5bfa2" /><rect x="-19" y="-18" width="37" height="33" rx="3" fill="#f5ebd6" />
    <path d="M-19 -15 q0 -3 3 -3 h32 q2 0 2 4 v5 h-37Z" fill="#b4644d" stroke="none" />
    <path d="M-10 -21 v7 m19 -7 v7" stroke="#a8b7b4" stroke-width="3" />
    <text text-anchor="middle" y="10" fill="#594735" font-size="19" font-weight="700" font-family="system-ui,sans-serif" stroke="none">{n}</text>
    {#if fold>0 && fold<1}<path d="M-18 15 Q-5 {13-27*fold} 17 {-5-6*fold} L17 {15-24*fold}Z" fill="#d2c8b3" />{/if}
  </g>
{/snippet}
{#snippet scoop(x:number,y:number,scale:number,full:number,angle:number)}
  <g transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(11 0)">
    <KitchenLadle {full} liquid={gravy} />
    {#if full>0}<g transform="translate(-11 -2) scale({.21*full})">{@render portion(1,.4)}</g>{/if}
  </g>
{/snippet}

{#snippet cool()}
  {@const t=part(p,.035,.56)*2}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const dip=ease(f,.025,.17)}
  {@const across=ease(f,.20,.53)}
  {@const pour=ease(f,.54,.75)}
  {@const back=n===0?ease(f,.77,1):0}
  {@const load=(dip-pour)}
  {@const close=ease(p,.63,.74)}
  {@const fridgeIn=ease(p,.59,.79)}
  {@const remove=ease(p,.54,.70)}
  {@const cool=1-ease(p,.51,.69)}
  {@const travel=across*(1-back)}
  {@const x=mix(src[0],trays[n][0],travel)}
  {@const y=mix(src[1]-15*(1-dip),trays[n][1]-22,travel)-32*Math.sin(travel*Math.PI)-14*back}
  <g transform="translate({325*(1-fridgeIn)} 0)">{@render fridge()}</g>
  <g transform="translate({src[0]-196*remove} {src[1]-37*remove}) scale(.86)">
    {@render vessel()}
    {#if n+dip<2}<g transform="scale({Math.sqrt(1-(n+dip)/2)})">{@render surface(19,1)}</g>{/if}
    <g opacity={Math.max(0,1-(n+dip)*.5)*.8}>{@render steam(1,-18,p)}</g>
  </g>
  {#each trays as v,i (v)}
    {@const store=ease(p,.73+i*.065,.90+i*.065)}
    {@const destX=i?242:194}
    {@const xx=mix(v[0],destX,store)}
    {@const yy=mix(v[1],131,store)-13*Math.sin(store*Math.PI)}
    {@const amount=ease(t,i+.56,i+.77)}
    <g transform="translate({xx} {yy}) scale({mix(.96,.38,store)})">{@render tub(amount,close)}<g opacity={amount*cool}>{@render steam(3,-11,p)}</g></g>
  {/each}
  {#if p<.58}<g opacity={1-ease(p,.53,.58)}>{@render scoop(x,y,.94,load,34*pour*(1-back))}</g>{/if}
  {#if pour>0 && pour<1}
    {#each [0,1,2] as i (i)}
      {@const fall=part(pour,.03+.09*i,.76+.09*i)}
      {#if fall>0 && fall<1}<g transform="translate({x-4+i*3} {y+5+16*fall*fall}) scale(.28 .40)">{@render portion(1)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet reheat()}
  {@const next=p>.50}
  {@const cycle=next?part(p,.55,.98):part(p,.01,.38)}
  {@const boil=ease(cycle,.08,.54)}
  {@const reduce=ease(cycle,.55,.99)}
  {@const cooling=ease(p,.35,.47)-ease(p,.54,.68)}
  {@const sx=160-323*cooling}
  {@const dayFlip=part(p,.43,.58)}
  <g transform="translate({sx} 119) scale(1.23)">
    {@render burner(0,54,.36+.55*boil)}{@render vessel()}
    <!-- The uncovered pot remains on the burner. A wet rim recedes, exposing more solids. -->
    <ellipse rx="60.3" ry="15.4" fill="#886341" stroke="none" />
    <g transform="translate(0 {1.8*reduce}) scale({1-.035*reduce} {1-.045*reduce})">{@render surface(19,1)}</g>
    <ellipse rx={60-1.6*reduce} ry={15-.65*reduce} fill="#9a7454" opacity={.55*(1-reduce)} stroke="none" />
    {@render bubbles(p*1.6,0,0,49,10,boil)}{@render bubbles(p*1.9+.45,0,1,43,8,.75*boil)}
    <g opacity={boil}>{@render steam(-23,-17,p)}{@render steam(24,-20,p+.29)}</g>
  </g>
  {#if cooling>0}<g transform="translate({320*(1-cooling)-46} 0)">
    {@render fridge()}
    {#each [0,1] as i (i)}<g transform="translate({194+i*46} 132) scale(.38)">{@render tub(1,1)}</g>{/each}
  </g>{/if}
  {@render dayCard(next?3:2,dayFlip)}
{/snippet}

{#snippet frozenSection()}
  <!-- Open the separate top freezer compartment of the same kitchen refrigerator. -->
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <rect x="161" y="17" width="112" height="37" rx="3" fill="#bad3d8" stroke="#819ca1" />
  <path d="M162 18 h109 l-7 6 -4 -2 -5 3 -6 -3 -8 2 -6 -2 -9 2 -7 -1 -4 3 -6 -3 -6 1 -6 -2 -8 3Z" fill="#edf8f7" stroke="none" />
  <path d="M167 47 h99 l5 5 H161Z" fill="#dceceb" stroke="#91acb3" stroke-width="1" />
  <g transform="translate(254 32) scale(.67)">{@render snowflake()}</g>
  <g transform="matrix(.30 .09 0 1 275 16)">
    <rect width="115" height="39" rx="4" fill="#d6e5e3" stroke="#869da0" />
    <path d="M12 29 h30" stroke="#789197" stroke-width="3" />
    <g transform="translate(83 18)">{@render snowflake()}</g>
  </g>
  <rect x="160" y="61" width="114" height="109" rx="4" fill="#d6e3df" stroke="#849e9e" /><path d="M167 72 v24" stroke="#778f90" stroke-width="3.4" />
{/snippet}
{#snippet serve()}
  {@const t=part(p,.025,.48)*2}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const dip=ease(f,.02,.15)}
  {@const across=ease(f,.17,.53)}
  {@const pour=ease(f,.54,.77)}
  {@const back=n===0?ease(f,.78,1):0}
  {@const a=across*(1-back)}
  {@const leave=ease(p,.49,.66)}
  {@const freezer=ease(p,.51,.71)}
  {@const slide=ease(p,.75,.91)}
  {@const plateX=mix(164,86,leave)}
  {@const x=mix(91,plateX+(n?11:-12),a)}
  {@const y=mix(71-15*(1-dip),137,a)-30*Math.sin(a*Math.PI)-14*back}
  {@const served=(n+pour)/2}
  <defs><clipPath id="{id}-cabinet"><rect x="152" y="8" width="125" height="182" /></clipPath></defs>
  {#if freezer>0}<g transform="translate({322*(1-freezer)-9} 12) scale(.99)">{@render frozenSection()}</g>{/if}
  <g transform="translate({91-204*leave} {71-30*leave}) scale(.87)">{@render vessel()}
    <g transform="scale({1-.15*served})">{@render surface(19,1)}</g>{@render steam(8,-18,p)}
  </g>
  <g transform="translate({plateX} 160) scale({1.33-.21*leave} 1.21)">{@render plate()}
    <g transform="translate(0 -3)">{@render portion(served,.95)}</g>
    <g opacity={served}>{@render steam(-5,-19,p)}</g>
  </g>
  {#if p<.53}<g opacity={1-ease(p,.48,.53)}>{@render scoop(x,y,.92,dip-pour,35*pour*(1-back))}</g>{/if}
  {#if pour>0 && pour<1}<g transform="translate({x} {y+6+13*pour}) scale({.23*Math.sin(pour*Math.PI)} .32)">{@render portion(1)}</g>{/if}
  {#if freezer>0}
    <!-- A separate, already chilled, lidded portion: never move the steaming plate into the freezer. -->
    <g transform="translate({mix(156,205,slide)+322*(1-freezer)} {mix(107,52,slide)-8*Math.sin(slide*Math.PI)}) scale({mix(.69,.50,slide)})">{@render tub(1,1)}</g>
  {/if}
  {@render dayCard(3)}
{/snippet}

{#if step===22}{@render cool()}
{:else if step===23}{@render reheat()}
{:else if step===24}{@render serve()}{/if}
