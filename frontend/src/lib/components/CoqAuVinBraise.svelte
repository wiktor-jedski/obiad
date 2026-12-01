<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { casserole, oil, fond } from './BeefBourguignonFood.svelte';
  import { cupPour, lid, paste } from './OssobucoFood.svelte';
  import { bubbling } from './BeefPumpkinStewFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spicePass } from './DuckBreastWithCherrySauceFood.svelte';
  import { chicken, joints, garlic, pool, piece, bites, bouquet } from './CoqAuVinFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const crumbs=Array.from({length:34},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.5)/34);return [r*78*Math.cos(a),r*15*Math.sin(a)]});
  const cx=150,cy=103;
  const checkOrder=[0,2,4,6,3,5,1,7];
</script>

{#snippet vessel(x:number,y:number,k:number)}
  <g transform="translate({x} {y}) scale({k}) translate(-160 -93)">{@render casserole(-1,'#776149')}</g>
{/snippet}
{#snippet specks(x:number,y:number,k:number,spread:number,brown:number)}
  {#each crumbs as a,i (a)}<g transform="translate({x+k*a[0]*spread} {y+k*a[1]*spread}) scale({k*.83})">{@render garlic(i,brown)}</g>{/each}
{/snippet}
{#snippet scraping(x:number,y:number,s:number)}
  {@const q=part(s,.14,.82)*Math.PI*4}
  {@const touch=ease(s,0,.14)-ease(s,.82,1)}
  {#if touch>0}<g opacity={Math.min(1,touch*3)}><WoodenSpoon x={x-43*Math.cos(q)} y={y+6*Math.sin(q)-31*(1-touch)} angle={27+19*Math.sin(q)}/></g>{/if}
{/snippet}
{#snippet sauteGarlic()}
  {@const drop=ease(p,.16,.34)}
  {@const stir=part(p,.40,.96)}
  {@const distribute=ease(stir,.1,.76)}
  {@render burner(cx,cy+81,.68)}{@render vessel(cx,cy,.96)}
  <g transform="translate({cx} {cy})">{@render oil(.53)}{@render fond(.84)}{@render bubbling(p,.21*drop)}</g>
  {#if p<.45}<g transform="translate({cx-43-42*ease(p,.31,.45)} 55) rotate({-35*ease(p,.05,.18)}) scale(.72)" opacity={1-ease(p,.35,.45)}>{@render spoon()}</g>{/if}
  {@render specks(cx-43+43*distribute,mix(53,cy,drop),.94,.13+.87*distribute,ease(p,.47,.91))}
  {@render scraping(cx,cy,stir)}
{/snippet}
{#snippet brandy()}
  {@const shift=ease(p,.025,.21)-ease(p,.50,.65)}
  {@const x=99+120*shift}
  {@const k=.66}
  {@const dose=ease(p,.28,.45)}
  {@const scrape=part(p,.63,.98)}
  {@const evaporate=ease(scrape,.13,.94)}
  {@const level=dose*(1-.96*evaporate)}
  <g transform="translate(99 {cy+84*k}) scale({k})">{@render burner(0,0,.38+.51*ease(p,.51,.66))}</g>{@render vessel(x,cy,k)}
  <g transform="translate({x} {cy}) scale({k})">{@render oil(.47)}{@render fond(.84,evaporate*.88)}
    {#if level>0}<ellipse rx={73*Math.sqrt(level)} ry={15*Math.sqrt(level)} fill="#c28847" stroke="#9f7041" fill-opacity=".85"/>{/if}
    {@render bubbling(p,.82*level*(1-shift))}
  </g>
  {@render specks(x,cy,k,1,1)}
  {#if p>.208 && p<.5}<g opacity={ease(p,.208,.24)-ease(p,.46,.5)}>{@render cupPour(part(p,.22,.49),224,69,219,cy,'#bd7940',.57,.62)}</g>{/if}
  {@render scraping(x,cy,scrape)}
  {#if scrape>0}<g opacity={Math.sin(Math.PI*scrape)*.7}>{@render steam(x,cy-5,p)}</g>{/if}
{/snippet}

{#snippet meat(i:number,progress:number,braised=0,fromX=246,fromY=48)}
  {@const a=joints[i]}
  {@const x=mix(fromX+a[0]*.63,cx+a[0]*.91,progress)}
  {@const y=mix(fromY+a[1]*.65,cy+a[1]*.90,progress)-19*Math.sin(Math.PI*progress)}
  <g transform="translate({x} {y}) rotate({a[2]}) scale({.59+.07*progress})">{@render chicken(id,i,1,braised,1)}</g>
{/snippet}
{#snippet braise()}
  {@const returning=step===11}
  {@const liquid=step===12}
  {@const tying=step===13}
  {@const coverPan=step===14}
  {@const simmer=step===15}
  {@const stir=liquid?part(p,.56,.996):0}
  {@const turns=part(stir,.15,.80)*Math.PI*4}
  {@const reduce=coverPan?ease(p,.66,.94):simmer?1:0}
  {@const tied=tying?ease(p,.20,.43):1}
  {@const dropHerbs=tying?ease(p,.47,.65):step>13?1:0}
  {@const lift=simmer?ease(p,.01,.14)-ease(p,.35,.46)+ease(p,.59,.68):coverPan?1-ease(p,.52,.71):1}
  {@const concentration=simmer?.34+.23*ease(p,.45,.69):.34}
  {@const wine=returning?.21*ease(p,.53,.70):liquid?.21+.58*ease(p,.06,.24)+.21*ease(p,.31,.46):1}
  {@const solids=coverPan?part(p,.11,.45):step>14?1:0}
  {@render burner(cx,cy+78,.88-.57*reduce)}{@render vessel(cx,cy,.92)}
  <g transform="translate({cx} {cy}) scale(.92)">
    {@render oil(.40)}{@render fond(returning?.23:0,returning?ease(p,.71,.96):1)}{@render pool(wine,concentration)}
    {@render bubbling(p,returning?.25*wine:simmer?.24:.42-.18*reduce)}
  </g>
  {#if returning || liquid}{@render specks(cx,cy,.81,1,1)}{/if}
  {#if returning}
    {@const tip=ease(p,.08,.28)-ease(p,.43,.50)}
    <g transform="translate(246 48) rotate({-17*tip}) scale(.71 .84)" opacity={1-ease(p,.44,.51)}>{@render plate()}<ellipse rx={50*(1-ease(p,.30,.42))} ry={9*(1-ease(p,.30,.42))} fill="#9c6846" stroke="none"/></g>
    {#if p>.25 && p<.44}<path d="M190 60 Q177 76 169 {cy}" fill="none" stroke="#af7f51" stroke-width={3*(ease(p,.25,.30)-ease(p,.39,.44))}/>{/if}
  {/if}
  {#each joints as a,i (a)}
    {#if i<6}{@render meat(i,returning?ease(p,.08+.034*i,.21+.034*i):1,simmer?.69*ease(p,.45,.66):0)}{/if}
  {/each}
  {#if returning}
    {#if p>.46 && p<.76}<g opacity={ease(p,.46,.49)-ease(p,.72,.76)}>{@render cupPour(part(p,.48,.74),180,59,157,cy,'#863e51',.55,.77)}</g>{/if}
    {@render scraping(cx-4,cy+4,part(p,.71,.99))}
  {:else if liquid}
    {#if p<.29}<g opacity={1-ease(p,.255,.29)}>{@render cupPour(part(p,.012,.27),142,58,136,cy,'#843b51',1,.84)}</g>{/if}
    {#if p>.265 && p<.52}<g opacity={ease(p,.265,.29)-ease(p,.48,.52)}>{@render cupPour(part(p,.277,.51),172,60,158,cy,'#c9a260',.74,.81)}</g>{/if}
    {@const drop=ease(p,.56,.65)}
    {@const blend=ease(stir,.24,.63)}
    {#if p>.49 && p<.69}<g transform="translate({119-22*ease(p,.63,.69)} 58) rotate({-32*ease(p,.51,.58)}) scale(.73)" opacity={ease(p,.49,.52)-ease(p,.65,.69)}>{@render spoon()}</g>{/if}
    {#if p>.49 && blend<1}<g transform="translate({mix(119,132,drop)} {mix(56,cy+1,drop)}) scale({.57*(1-.86*blend)} {.57*(1-.86*blend)})" opacity={ease(p,.49,.52)*(1-blend)}>{@render paste()}</g>{/if}
    {#if stir>0 && stir<1}<g opacity={ease(stir,0,.18)-ease(stir,.86,1)}><WoodenSpoon x={cx-35*Math.cos(turns)} y={cy+5+7*Math.sin(turns)-25*(1-ease(stir,0,.22))} angle={21+15*Math.sin(turns)}/></g>{/if}
  {/if}
  {#if step>=13}
    <g transform="translate({mix(103,cx+8,dropHerbs)} {mix(53,cy+2,dropHerbs)-8*Math.sin(Math.PI*dropHerbs)}) scale({mix(1.05,.60,dropHerbs)})">
      {@render bouquet(tying?ease(p,.035,.23):1,tied,step>14?.7:0)}
    </g>
    {#if tying}
      {#each [true,false] as pepper,i (pepper)}
        {@const f=part(p,.65+i*.145,.80+i*.145)}
        {#if f>0 && f<1}{@render spicePass(f,118,181,cy-2,cy+4,pepper)}{/if}
        {#each [-33,-16,1,17,32] as dx,j (dx)}<circle cx={cx+dx+(i?4:0)} cy={cy+(j%3-1)*6} r={pepper?.95:1.2} opacity={ease(f,.12+j*.12,.21+j*.12)} fill={pepper?'#392d24':'#faf2d8'} stroke="none"/>{/each}
      {/each}
    {/if}
  {/if}
  {#if step>=14}
    {#if coverPan}<g transform="translate(232 50) rotate({-24*(ease(p,.03,.13)-ease(p,.44,.52))}) scale(.77 .91)" opacity={1-ease(p,.45,.53)}>{@render plate()}</g>{/if}
    {#each bites as b,n (b)}
      {@const fall=coverPan?ease(solids,n*.011,.59+n*.011):1}
      {@const x=mix(232+b.pt[0]*.65,cx+b.pt[0]*.94,fall)}
      {@const y=mix(49+b.pt[1]*.66,cy+b.pt[1]*.88,fall)-7*Math.sin(Math.PI*fall)}
      <g transform="translate({x} {y}) rotate({n*19}) scale({b.kind==='bacon'?.52:.60})">{@render piece(b.kind,b.i,1)}</g>
    {/each}
  {/if}
  {#if simmer}
    {#if p<.37}<g transform="translate(249 51) scale(.66 .86)" opacity={1-ease(p,.30,.37)}>{@render plate()}</g>{/if}
    {#each [6,7] as i (i)}
      {@const f=part(p,.14+(i-6)*.10,.236+(i-6)*.10)}
      {@const travel=ease(f,.07,.87)}
      {@const bx=249+(i===6?-24:24)}
      {@const by=52+(i-6)*3}
      {@const x=mix(bx,cx+joints[i][0]*.91,travel)}
      {@const y=mix(by,cy+joints[i][1]*.90,travel)-19*Math.sin(Math.PI*travel)}
      <g transform="translate({x} {y}) rotate({joints[i][2]}) scale(.66)">{@render chicken(id,i,1,.69*ease(p,.45,.66),1)}</g>
      {#if f>0 && f<1}<g transform="translate({x} {y-2}) scale(.70)">{@render tongs(1-ease(f,0,.10)+ease(f,.86,1))}</g>{/if}
    {/each}
  {/if}
  {#if lift<1}<g transform="translate({cx-12*lift} {cy-56*lift}) rotate({-6*lift}) scale(.94)" opacity={1-ease(lift,.73,1)}>{@render lid()}</g>{/if}
  {#if simmer}
    {#if p>.44 && p<.67}<g transform="translate(60 42) scale(1.18)">{@render clock(0,0,'50–60′',part(p,.45,.60))}</g>{/if}
    {#if p>.67}
      {@const probes=8*part(p,.67,.983)}
      {@const j=Math.min(7,Math.floor(probes))}
      {@const from=joints[checkOrder[j]]}
      {@const to=joints[checkOrder[Math.min(7,j+1)]]}
      {@const f=probes-j}
      {@const move=j===7?0:ease(f,.44,1)}
      {@const x=cx+mix(from[0],to[0],move)*.91-6}
      {@const y=cy+mix(from[1],to[1],move)*.90-1-12*Math.sin(Math.PI*move)}
      <g transform="translate({x} {y}) scale(.92) translate(-171 -134)">{@render thermometer(j===0?.68+.32*ease(f,0,.30):1,move>0?'– –':'74°C')}</g>
    {/if}
  {/if}
{/snippet}
{#if step===9}{@render sauteGarlic()}{:else if step===10}{@render brandy()}{:else}{@render braise()}{/if}
