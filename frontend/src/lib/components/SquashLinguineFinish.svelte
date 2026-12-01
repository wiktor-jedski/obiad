<svelte:options namespace="svg" />
<script lang="ts">
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  import Skillet from './Skillet.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { leaves, sage, ribbons, oilDish, sauceJug, sauce } from './SquashLinguineFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tau=Math.PI*2;
  function leafPose(i:number,t:number){
    const s=leaves[i],f=part(t-i),fly=ease(f,.22,.71);
    return {f,x:mix(90+.67*s[0],232+.82*s[0],fly),y:mix(115+.67*s[1],143+.91*s[1],fly)-40*Math.sin(fly*Math.PI),a:s[2]+10*Math.sin(fly*Math.PI),size:mix(.67,.88,fly)};
  }
</script>

{#snippet nest(color:number)}
  <g transform="scale(1.13 1.12)">{@render ribbons(1,color)}</g>
  <g transform="translate(-5 -6) rotate(-5) scale(.74 .87)">{@render ribbons(1,color)}</g>
{/snippet}

{#snippet oil(amount:number)}
  <g transform="translate(146 120) scale(1.08 1.70) translate(-153 -115)">{@render pistoOil(amount)}</g>
{/snippet}

{#snippet frySage()}
  {@const tilt=ease(p,.025,.10)-ease(p,.22,.30)}
  {@const pour=ease(p,.12,.225)}
  {@const away=ease(p,.245,.35)}
  {@const enter=ease(p,.235,.35)}
  {@const clear=ease(p,.61,.725)}
  {@const tip=ease(p,.35,.47)-ease(p,.59,.65)}
  {@const a=.42*tip}
  {@const px=96-132*(1-enter)-110*clear}
  {@const py=60-11*clear}
  {@render burner(146,177,ease(p,.025,.22)*.69)}<Skillet/>
  {@render oil(pour)}
  {#if away<1}
    <g transform="translate({155+65*away} {64-19*away}) rotate({-41*tilt}) translate(33 0)" opacity={1-away}>{@render oilDish(1-pour)}</g>
    {@render stream('M155 64 Q149 80 144 119',.09,.24,p,'#e6c46c',3)}
  {/if}
  {#if enter>0 && clear<1}<g transform="translate({px} {py}) rotate({a*180/Math.PI}) scale(.74)" opacity={enter-clear}>{@render plate()}</g>{/if}
  {#each leaves as l,i (l)}
    {@const at=.39+i*.028}
    {@const slide=ease(p,at-.075,at+.013)}
    {@const fall=ease(p,at+.013,at+.135)}
    {@const sx=mix(l[0]*.63,41,slide)}
    {@const sy=mix(l[1]*.56,0,slide)}
    {@const dx=mix(px+sx*Math.cos(a)-sy*Math.sin(a),146+l[0],fall)}
    {@const dy=mix(py+sx*Math.sin(a)+sy*Math.cos(a),120+l[1],fall*fall)}
    {@const crisp=ease(p,at+.15,.93)}
    {#if enter>0}<g transform="translate({dx} {dy}) rotate({l[2]+17*slide*(1-fall)+15*Math.sin(crisp*Math.PI)}) scale({mix(.65,1,fall)})" opacity={enter}>{@render sage(crisp)}</g>{/if}
    {#if fall===1 && crisp<1}
      {@const bubble=(p*6+i*.31)%1}
      <g fill="none" stroke="#eed577" stroke-width="1.15" opacity={.88*(1-bubble)*(1-.75*crisp)}><ellipse cx={dx-8} cy={dy+5} rx={1.6+2*bubble} ry={1+.85*bubble}/><circle cx={dx+8} cy={dy-4} r={1+1.6*bubble}/></g>
    {/if}
  {/each}
{/snippet}

{#snippet drainSage()}
  {@const arrange=ease(p,.01,.17)}
  {@const t=6*part(p,.19,.95)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const pos=leafPose(k,t)}
  {@const next=leafPose(Math.min(k+1,5),0)}
  {@const release=ease(pos.f,.75,.86)}
  {@const reset=ease(pos.f,.82,1)}
  {@const size=mix(1,.67,arrange)}
  {@const cx=mix(146,90,arrange)}
  {@const cy=mix(120,115,arrange)}
  <g transform="translate({cx} {cy}) scale({size}) translate(-146 -120)">{@render burner(146,177,0)}<Skillet/>{@render oil(1)}</g>
  {#if arrange>0}<g transform="translate(232 143) scale(1.29 1.42)" opacity={arrange}>{@render paper(ease(t,.8,5.9)*.69)}</g>{/if}
  {#each leaves as l,i (l)}
    {@const loc=leafPose(i,t)}
    {@const x=arrange<1?cx+size*l[0]:loc.x}
    {@const y=arrange<1?cy+size*l[1]:loc.y}
    {@const drop=ease(t,i+.35,i+.56)}
    <g transform="translate({x} {y}) rotate({loc.a}) scale({arrange<1?size:loc.size})">{@render sage(1)}</g>
    {#if drop>0 && drop<1}<ellipse cx={x-5} cy={y+4+18*drop} rx="1.4" ry="2.3" fill="#d5b455" stroke="none" opacity={1-drop}/>{/if}
  {/each}
  {#if arrange>0 && p<.99}
    {@const approach=1-ease(p,.10,.20)}
    {@const exit=ease(p,.944,.99)}
    {@const tx=mix(pos.x,k<5?next.x:pos.x+27,reset)}
    {@const ty=mix(pos.y,k<5?next.y:pos.y-25,reset)-23*Math.sin(reset*Math.PI)-36*approach-24*exit}
    <g transform="translate({tx} {ty}) rotate(-14) scale(.65)" opacity={ease(p,.09,.16)-exit}>{@render tongs(1-ease(pos.f,.04,.20)+release-reset)}</g>
  {/if}
{/snippet}

{#snippet coat()}
  {@const tip=ease(p,.02,.13)-ease(p,.26,.34)}
  {@const fall=ease(p,.14,.275)}
  {@const slide=ease(p,.075,.16)}
  {@const remove=ease(p,.27,.39)}
  {@const jugIn=ease(p,.265,.37)}
  {@const angle=-24*ease(p,.36,.425)-52*ease(p,.425,.615)+76*ease(p,.615,.69)}
  {@const pour=ease(p,.46,.615)}
  {@const jugOut=ease(p,.61,.70)}
  {@const toss=part(p,.635,.955)}
  {@const wave=Math.sin(toss*tau*2)}
  {@const lift=Math.sin(toss*tau)**2}
  {@const mixed=ease(p,.64,.936)}
  {@const nx=mix(84+31*slide,146,fall)+12*wave}
  {@const ny=mix(53+13*slide,120,fall*fall)-23*lift}
  {@render burner(146,177,.62)}
  <g transform="translate({5*wave} {-5*lift}) rotate({-6*wave} 146 120)"><Skillet/>{@render oil(1-.48*fall)}</g>
  {#if remove<1}<g transform="translate({84-112*remove} {53-18*remove}) rotate({28*tip}) scale(.69)" opacity={1-remove}>{@render colander()}</g>{/if}
  <g transform="translate({nx+5*wave} {ny-5*lift}) rotate({28*tip*(1-fall)-6*wave}) scale({mix(.70,1,fall)} {mix(.70,1,fall)+.44*Math.sin(fall*Math.PI)+.20*lift})">
    {#if mixed<1}{@render nest(0)}{/if}
    {#if pour>0}
      <clipPath id="{id}-coat"><ellipse cx={13*(1-mixed)} cy={-3*(1-mixed)} rx={23*Math.sqrt(pour)+64*mixed} ry={11*Math.sqrt(pour)+19*mixed}/></clipPath>
      <g clip-path="url(#{id}-coat)">{@render nest(1)}</g>
      <ellipse cx={13*(1-mixed)} cy="-4" rx={17*Math.sqrt(pour)*(1-mixed)} ry={4.8*Math.sqrt(pour)*(1-mixed)} fill={sauce} stroke="none"/>
    {/if}
  </g>
  {#if jugIn>0 && jugOut<1}
    <g transform="translate({164+108*(1-jugIn)+116*jugOut} {69-13*jugOut}) rotate({angle}) scale(.75) translate(40 45)" opacity={jugIn-jugOut}>{@render sauceJug(id,1-pour,1,0,angle)}</g>
    {@render stream('M164 69Q162 90 159 116',.425,.635,p,sauce,6.7)}
  {/if}
  <g transform="translate(164 {98-14*lift})">{@render steam(p,.24+.57*mixed)}</g>
{/snippet}

{#snippet serve()}
  {@const arrange=ease(p,.015,.15)}
  {@const transfer=ease(p,.18,.38)}
  {@const clear=ease(p,.365,.50)}
  {@const cx=mix(146,83,arrange)-185*clear}
  {@const cy=mix(120,98,arrange)-12*clear}
  {@const size=mix(1,.64,arrange)}
  {@const px=mix(214,160,clear)}
  {@const py=143}
  {@const nx=mix(cx,px,transfer)}
  {@const ny=mix(cy,py-2,transfer)-44*Math.sin(transfer*Math.PI)}
  {#if arrange>0}<g transform="translate({px} {py}) scale(1.50 1.48)" opacity={arrange}>{@render plate()}</g>{/if}
  {#if clear<1}<g transform="translate({cx} {cy}) scale({size}) translate(-146 -120)"><Skillet/>{@render oil(.55)}</g>{/if}
  <g transform="translate({nx} {ny}) scale({mix(size,1.20,transfer)} {mix(size,1.25,transfer)+.40*Math.sin(transfer*Math.PI)})">{@render nest(1)}</g>
  <g transform="translate({nx+20} {ny-18})">{@render steam(p,.55)}</g>
  {#if p<.46}
    {@const grip=ease(p,.095,.175)-ease(p,.375,.435)}
    <g transform="translate({nx+26*(1-grip)} {ny-45*(1-grip)}) rotate(-20) scale(.82)" opacity={ease(p,.08,.14)-ease(p,.39,.455)}>{@render tongs(1-grip)}</g>
  {/if}
  {@const enter=ease(p,.465,.54)}
  {@const leave=ease(p,.82,.955)}
  {@const tip=.44*(ease(p,.54,.66)-ease(p,.82,.90))}
  {@const sx=134-165*(1-enter)-170*leave}
  {@const sy=64-12*leave}
  {#if enter>0 && leave<1}<g transform="translate({sx} {sy}) rotate({tip*180/Math.PI}) scale(.81 .78)" opacity={enter-leave}>{@render paper(.67)}</g>{/if}
  {#each leaves as l,i (l)}
    {@const at=.59+.034*i}
    {@const slide=ease(p,at-.058,at+.018)}
    {@const drop=ease(p,at+.018,at+.14)}
    {@const lx=mix(.56*l[0],41,slide)}
    {@const ly=mix(.63*l[1],3,slide)}
    {@const x=mix(sx+lx*Math.cos(tip)-ly*Math.sin(tip),px+l[0]*1.05,drop)}
    {@const y=mix(sy+lx*Math.sin(tip)+ly*Math.cos(tip),py-7+l[1]*.81,drop*drop)}
    {#if enter>0}<g transform="translate({x} {y}) rotate({l[2]+19*Math.sin(drop*Math.PI)}) scale({mix(.66,.83,drop)})" opacity={enter}>{@render sage(1)}</g>{/if}
  {/each}
{/snippet}

{#if step===10}{@render frySage()}
{:else if step===11}{@render drainSage()}
{:else if step===12}{@render coat()}
{:else if step===13}{@render serve()}
{:else if step===14}
  <clipPath id="{id}-fridge-view"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge-view)"><Leftovers step={6} progress={p}>
    {#snippet leftovers()}
      <g transform="scale(.71 .77)">{@render nest(1)}
        {#each leaves as l (l)}<g transform="translate({l[0]*.85} {l[1]*.74-3}) rotate({l[2]}) scale(.70)">{@render sage(1)}</g>{/each}
      </g>
    {/snippet}
  </Leftovers></g>
{/if}
