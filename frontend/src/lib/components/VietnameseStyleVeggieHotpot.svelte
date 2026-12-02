<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './VietnameseStyleVeggieHotpotPrep.svelte';
  import Serve from './VietnameseStyleVeggieHotpotServe.svelte';
  import { broth,cx,cy,food,morsel,rotated,type Kind } from './VietnameseStyleVeggieHotpotFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tipped,transfer } from './KungPoPrawnsFood.svelte';
  import { oilBottle,cover,steam } from './ChickenCouscousTools.svelte';
  import { pourJug } from './FishStewWithRouilleFood.svelte';
  import { minutes,sites } from './MejadraKitchen.svelte';
  import { ease,part,mix,spoon } from './ZucchiniKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const plateLip={x:164,y:69,r:-66,s:.71};
  const sugar=sites(29),bubbles=sites(13);
  const oil=$derived(step===6?ease(p,.14,.56):1);
  const fry=$derived(step===7?ease(p,.38,.94):step>7?1:0);
  const stock=$derived(step===8?ease(part(p,.67,.99),.34,.74):step>8?1:0);
  const soy=$derived(step===8?ease(part(p,.28,.49),.40,.73):step>8?1:0);
  const sweet=$derived(step===8?part(p,.475,.685):step>8?1:0);
  const covered=$derived(step===9?ease(p,.035,.43):step===10?1-ease(p,.02,.29):0);
  const fog=$derived(step===9?ease(p,.46,.91):step===10?1-ease(p,.04,.32):0);
  const simmer=$derived(step===9?ease(p,.34,.68):step>=10?1:0);
  const tender=$derived(step===10?ease(p,.62,.94):step>10?1:0);
  const stir=$derived(step===11?ease(p,.39,.91):step>11?1:0);
</script>

{#snippet lid(close:number,condensation:number)}
  <g transform="translate({mix(54,cx,close)} {mix(73,cy,close)-42*Math.sin(close*Math.PI)}) rotate({-24*(1-close)}) scale({mix(.49,.85,close)} {mix(.45,.65,close)}) translate(-146 -120)">{@render cover(0,condensation)}</g>
{/snippet}

{#snippet scatter(kind:Kind,t:number,motion:number,cook:number)}
  {#if t<1}<g transform={tipped(t,plateLip)} opacity={1-ease(t,.78,1)}>{@render plate()}</g>{/if}
  {#each food[kind] as v (v.i)}
    {@const f=kind==='mince'?fry:1}
    {@const point=rotated(v,motion)}
    {@const x=cx+mix(-10+v.x*.53,point.x,f)}
    {@const y=cy+mix(v.y*.65,point.y,f)}
    {@const settled=t>=1}
    {@const move=settled?null:transfer(t,plateLip,v.x*.83,v.y*.93,x,y,v.i)}
    <g transform="translate({move?.x??x} {move?.y??y}) rotate({v.angle*(kind==='squash'?.50:1)+(move?.turn??0)+13*Math.sin(motion*Math.PI)}) scale({mix(.75,1,move?.fall??1)})">
      {@render morsel(kind,v.i,cook)}
    </g>
  {/each}
{/snippet}

{#snippet stirSpoon(t:number)}
  {@const reach=ease(t,0,.14)-ease(t,.86,1)}
  {@const a=ease(t,.13,.86)*Math.PI*2.7}
  {#if reach>0}<g opacity={Math.min(1,reach*3)}><WoodenSpoon x={cx+43*Math.sin(a)+26*(1-reach)} y={cy+9*Math.cos(a)-39*(1-reach)} angle={31-22*Math.sin(a)}/></g>{/if}
{/snippet}

{#snippet condiment(t:number,granulated:boolean)}
  {@const visible=ease(t,0,.12)-ease(t,.82,1)}
  {@const tilt=ease(t,.16,.40)-ease(t,.73,.85)}
  {@const drain=ease(t,.34,.69)}
  {@const x=granulated?139:163}
  {@const y=86-14*(1-visible)}
  {#if visible>0}
    <g opacity={visible} transform="translate({x} {y}) rotate({-43*tilt}) scale(.92) translate(12 -3)">
      {@render spoon()}
      {#if drain<1}<g transform="scale({1-.85*drain} {1-drain})" stroke-width=".8">
        {#if granulated}
          <path d="M-12 2Q-13 -2 -8 -4Q-4 -9 1 -7Q7 -9 10 -5Q15 -4 12 -1Q2 5 -10 5Z" fill="#ac763e" stroke="#896036"/>
          {#each sugar as grain (grain.i)}<circle cx={grain.x*10} cy={-2+grain.y*3.4} r=".95" fill={grain.i%2?'#d4a36a':'#906235'} stroke="none"/>{/each}
        {:else}<ellipse rx="12.3" ry="5.1" transform="rotate(-20)" fill="#5d392b" stroke="#784b33"/><path d="M-8 .3q2 -2 6 -2.7" stroke="#ba8d68" fill="none"/>{/if}
      </g>{/if}
    </g>
    <text x={x+72} y={y-17} opacity={visible} text-anchor="middle" stroke="none" fill="#f3e7d2" font-family="sans-serif" font-size="12" font-weight="bold">2 tsp</text>
  {/if}
  {#if !granulated}
    {@const head=part(t,.32,.40)}
    {@const tail=part(t,.66,.75)}
    {#if head>tail}<path d="M{x} {y}Q{x-4} {mix(y,cy,.5)} {x-5} {cy}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#62412e" stroke-width="3.8"/>{/if}
  {:else}
    {#each sugar as grain (grain.i)}
      {@const fall=part(t,.31+.34*grain.i/sugar.length,.48+.34*grain.i/sugar.length)}
      {#if fall>0 && fall<1}<circle cx={x+grain.x*14*fall} cy={mix(y,cy+3*grain.y,fall*fall)} r="1.55" fill={grain.i%3?'#ac773e':'#c49354'} stroke="#885e36" stroke-width=".6"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet hob()}
  {@render burner(cx,181,step===6?ease(p,.32,.72):step===9?1-.30*simmer:step>=10?.70:1)}
  {#if covered===0}{@render lid(0,0)}{/if}
  <g transform="translate({cx} {cy}) scale(1.27 1.06)">{@render saucepan(id,0,broth)}</g>
  <defs><clipPath id="{id}-mouth"><ellipse cx={cx} cy={cy} rx="76" ry="15.8"/></clipPath></defs>
  <g clip-path="url(#{id}-mouth)">
    {#if oil>0 && stock<1}
      <g transform="translate({cx} {cy+1}) scale({Math.sqrt(oil)})" opacity={1-stock}>
        <ellipse rx="54" ry="8.5" fill="#e1ba64" fill-opacity=".72" stroke="none"/>
        <path d="M-39 -1q12 -4 23 -3m22 9q13 .2 27 -3" fill="none" stroke="#f3d996" stroke-width="1.5"/>
      </g>
    {/if}
    {#if soy>0}<ellipse cx={158-5*soy} cy={cy} rx={48*soy} ry={9*soy} fill="#67412c" opacity=".92" stroke="none"/>{/if}
    {#if stock>0}<ellipse cx={mix(181,cx,stock)} cy={cy} rx={84*stock} ry={18*stock} fill={broth} stroke="none"/>{/if}
  </g>
  {#if step>=7}{@render scatter('mince',step===7?part(p,0,.41):1,stir+(step===7?3.9*fry*(1-fry):0),fry)}{/if}
  {#if step>=8}{@render scatter('squash',step===8?part(p,.01,.30):1,stir,step===9?simmer:step>9?1:0)}{/if}
  {#if sweet>0 && stock<1}
    <g opacity={1-stock}>{#each sugar as grain (grain.i)}
      {#if sweet>=.48+.34*grain.i/sugar.length}<circle cx={139+grain.x*14} cy={cy+3*grain.y} r="1.45" fill={grain.i%3?'#ab783d':'#ce9e61'} stroke="#90653a" stroke-width=".5"/>{/if}
    {/each}</g>
  {/if}
  {#if step>=10 && (step!==10 || p>=.285)}{@render scatter('beans',step===10?part(p,.285,.67):1,stir,tender)}{/if}
  {#if step>=11}{@render scatter('onions',step===11?part(p,.01,.44):1,stir,0)}{/if}
  {#if step===12}{@render scatter('leaves',part(p,.04,.91),0,0)}{/if}
  {#if simmer>0}
    <g clip-path="url(#{id}-mouth)" fill="none" stroke="#f1c782" stroke-width="1.25">
      {#each bubbles as b (b.i)}
        {@const phase=(p*3.2+b.i*.37)%1}
        <ellipse cx={cx+68*b.x} cy={cy+13.8*b.y-1.7*phase} rx={1+2.6*phase} ry={.5+1.1*phase} opacity={Math.sin(phase*Math.PI)*simmer*.8}/>
      {/each}
    </g>
    <g opacity={simmer*(.46-.2*covered)}>{@render steam(cx-43-20*covered,cy-7,p)}{@render steam(cx+45+20*covered,cy-9,p+.27)}</g>
  {/if}
  {#if covered>0}{@render lid(covered,fog)}{/if}
  {#if step===6}<g transform="translate({cx-159} {cy-120})">{@render oilBottle(.30*part(p,.015,.66))}</g>
  {:else if step===7}{@render stirSpoon(part(p,.35,.96))}<g opacity={ease(p,.54,.73)}>{@render minutes(5,255,42)}</g>
  {:else if step===8}
    {@render condiment(part(p,.28,.49),false)}{@render condiment(sweet,true)}
    {#if p>=.67}{@render pourJug(part(p,.67,.99),187,58,'#d6ad61',.8)}{/if}
  {:else if step===9}<g opacity={ease(p,.43,.65)}>{@render minutes(10,255,42)}</g>
  {:else if step===10}<g opacity={ease(p,.65,.82)}>{@render minutes(3,255,42)}</g>
  {:else if step===11}{@render stirSpoon(part(p,.355,.97))}{/if}
{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=5}<Prep {step} progress={p}/>
  {:else if step>=6 && step<=12}{@render hob()}
  {:else if step===13}<Serve progress={p}/>{/if}
</g>
