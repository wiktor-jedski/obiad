<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { soyPool } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { riceBed } from './CabbageRollFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { ingredients, meat as chicken, morsel, resting, type Kind, type Site } from './ChickenInChineseStyleWithPeanutsFood.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  const largestChicken=chicken[chicken.length-1];
  const id=$props.id();
  const tau=Math.PI*2;
  const spices=['salt','chili','pepper'] as const;
  const darkSoy='#775035';
  type Spice=typeof spices[number];
  const seasonAt=(i:number)=>[-32,1,32][i];
  const seasoning=Array.from({length:14},(_,i)=>({i, x:Math.cos(i*2.4)*Math.sqrt((i+.5)/14), y:Math.sin(i*2.4)*Math.sqrt((i+.5)/14)}));

  function load(kind:Kind) {
    if(step===9 && (kind==='chicken'||kind==='shallot')) return part(p,0,.395);
    if(step===10 && kind==='nut') return part(p,0,.345);
    if(step===10 && kind==='green') return part(p,.345,.68);
    return 1;
  }
  const direction=(kind:Kind)=>kind==='shallot'||kind==='green'?-1:1;
  function lip(t:number,kind:Kind) {
    const side=direction(kind), leave=ease(t,.79,1);
    return { x:-55*side-27*side*leave,y:-72-34*leave, a:side*46*(ease(t,.045,.30)-ease(t,.79,.98)) };
  }
  function entry(s:Site,kind:Kind,t:number,x:number,y:number) {
    const source=lip(t,kind), rad=source.a*Math.PI/180;
    const delay=(s.i%6)*.036;
    const slide=ease(t,.10+delay,.35+delay), fall=part(t,.35+delay,.59+delay);
    const dx=mix(21*s.x,29*direction(kind),slide), dy=mix(4.5*s.y-2,0,slide);
    return {x:mix(source.x+dx*Math.cos(rad)-dy*Math.sin(rad),x,fall), y:mix(source.y+dx*Math.sin(rad)+dy*Math.cos(rad),y,fall*fall),fall};
  }
  const off=$derived(step===11?ease(p,.02,.32):step>=12?1:0);
  const cook=$derived(step===9?ease(p,.38,.77):1);
  const turn=$derived(step===9?part(p,.40,.77):step===10?part(p,.665,.955):step===11?part(p,.62,.96):0);
  const wave=$derived(Math.sin(turn*2*tau));
  const stir=$derived(.73*wave);
  const poured=$derived(step===11?ease(p,.424,.605):step>11?1:0);
  const glaze=$derived(step===11?ease(p,.59,.91):step>11?1:0);
</script>

{#snippet base(move:number,heat:number)}
  <g transform={panToCounter(move)}>
    {@render burner(heat)}
    {#if move>0}
      <!-- Isolate the existing counter trivet; retain the wok's own stationary burner. -->
      <clipPath id="{id}-trivet"><rect x="130" y="147" width="111" height="39" /></clipPath>
      <g transform="translate(292 174) scale(1.3) translate(-183.42 -161.58)" opacity={ease(move,0,.65)}><g clip-path="url(#{id}-trivet)"><g>{@render counterBase(1,0)}</g></g></g>
    {/if}
  </g>
{/snippet}

{#snippet sourceBowl(kind:Kind,t:number)}
  {@const pos=lip(t,kind)}
  {#if t<1}<g transform="translate({pos.x} {pos.y}) rotate({pos.a})" opacity={1-ease(t,.82,1)}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet fleck(spice:Spice,i:number)}
  {#if spice==='salt'}<path d="M-1.6 0 L-.8 -1.5 1 -.9 1.6 .8 -.6 1.2Z" fill="#fff8df" stroke="#c6bda8" stroke-width=".45" />
  {:else if spice==='chili'}<path d="M-2 -.8 l3 -.9 1.3 1.1 -2 1.7 -2.4 -.8Z" fill={i%4?'#bd432b':'#e5a152'} stroke="#9b552e" stroke-width=".55" />
  {:else}<path d="M-1.8 .5 Q-2 -2 .1 -2 Q2.1 -2 2.2 .1 Q1.6 2 -1 .9 L.6 .2Z" fill="#9b6053" stroke="#69463b" stroke-width=".7" />{/if}
{/snippet}

{#snippet season(spice:Spice,k:number,t:number)}
  {@const x=seasonAt(k)}
  {@const tip=ease(t,.10,.35)-ease(t,.78,1)}
  {#if t>0 && t<1}
    {#if spice==='salt'}{@render salt(x,-60,t)}
    {:else}
      <g transform="translate({x} {-55-9*(1-tip)}) rotate({45*tip}) scale(.79)" opacity={ease(t,0,.11)-ease(t,.81,1)}>
        {@render spoon()}
        <g transform="rotate(-20)" opacity={1-ease(t,.32,.71)}>
          <ellipse cy="-2" rx="10" ry="4.7" fill={spice==='chili'?'#bc4a30':'#87544b'} stroke="none" />
          {#each seasoning as s (s.i)}<g transform="translate({s.x*9} {-2+s.y*3.1}) rotate({s.i*37})">{@render fleck(spice,s.i)}</g>{/each}
        </g>
      </g>
    {/if}
  {/if}
  {#each seasoning as s (s.i)}
    {@const f=part(t,.21+.022*s.i,.50+.022*s.i)}
    {#if f>0}<g transform="translate({x+s.x*mix(3,25,f)} {mix(-54+s.y*2,-3+s.y*9,f*f)}) rotate({s.i*41+f*72})">{@render fleck(spice,s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet cookInWok()}
  {@const toss=step===9?Math.sin(turn*2*tau):0}
  {@const probe=resting(largestChicken,'chicken',0)}
  {@render base(off,step===11?.70*(1-ease(p,0,.14)):step<11?.70:0)}
  <g transform={panToCounter(off)}>
    <g transform="translate({144+148*off+5*toss} {120-8*off-20*Math.sin(off*Math.PI)-6*Math.abs(toss)}) rotate({-4*toss})">
      {@render wok(step===9?1-.56*cook:.44)}
      {#if poured>0}{@render soyPool(14-12*glaze,1,12+56*glaze,4+10*glaze,poured)}{/if}
      {#if step===9}{@render sourceBowl('chicken',load('chicken'))}{@render sourceBowl('shallot',load('shallot'))}
      {:else if step===10 && p<.345}{@render sourceBowl('nut',load('nut'))}
      {:else if step===10 && p<.68}{@render sourceBowl('green',load('green'))}{/if}
      {#each ingredients as group (group.kind)}
        {@const adding=step===9 || (step===10 && (group.kind==='nut'||group.kind==='green'))}
        {@const visible=step>9 || group.kind==='chicken'||group.kind==='shallot'}
        {#if visible && !(step===10 && group.kind==='green' && p<.345)}
          {#each group.pieces as s (s.i)}
            {@const at=resting(s,group.kind,stir)}
            {@const landed=adding?entry(s,group.kind,load(group.kind),at.x,at.y):{...at,fall:1}}
            {@const meat=group.kind==='chicken'}
            {@const size=meat?(s===largestChicken?1.18:.86):group.kind==='shallot'?.81:group.kind==='green'?.83:1}
            <g transform="translate({landed.x} {landed.y-(s.i%2?7:13)*Math.max(0,toss)}) rotate({s.angle*.72+17*wave}) scale({mix(meat?.75:.62,size,landed.fall)})">
              {@render morsel(group.kind,s.i,cook,1,glaze)}
            </g>
          {/each}
        {/if}
      {/each}
      {#if step===11 && p>.31 && p<.665}
        {@const t=part(p,.31,.665)}
        <g opacity={ease(t,0,.09)-ease(t,.86,1)}>{@render cupPour(t,31,-53,14,1,darkSoy,.44,.74)}</g>
      {/if}
      {#if step===10 || step===11}
        {@const touch=ease(turn,0,.12)-ease(turn,.86,1)}
        {#if touch>0}<g opacity={Math.min(1,3*touch)}><WoodenSpoon x={41*Math.cos(turn*2*tau)} y={11*wave-27*(1-touch)} angle={19+16*Math.cos(turn*2*tau)} /></g>{/if}
      {/if}
      {#if cook>0}<g opacity={.75*cook}>{@render steam(-38,-18,p)}{@render steam(9,-20,p+.12)}</g>{/if}
      {#if step===9}<g transform="translate({probe.x-171} {probe.y-134})">{@render thermometer(part(p,.56,.98),'74°C')}</g>{/if}
      {#if step===12}
        {#each spices as spice,k (spice)}{@render season(spice,k,part(p,.01+k*.324,.334+k*.324))}{/each}
      {/if}
    </g>
  </g>
{/snippet}

{#snippet serve()}
  {@const enter=ease(p,.02,.25)}
  {@const leave=ease(p,.77,.94)}
  {@const tilt=ease(p,.19,.38)-ease(p,.76,.93)}
  {@const angle=-27*tilt}
  {@const rad=angle*Math.PI/180}
  {@const panScale=mix(.77,.57,enter)}
  {@const x=mix(111,174,enter)+125*leave}
  {@const y=mix(114,83,enter)-75*leave}
  {@const finish=ease(p,.77,.96)}
  {#if enter<1}<g opacity={1-enter}>{@render base(1,0)}</g>{/if}
  <g transform="translate(158 {147+98*(1-enter)-18*finish}) scale({1+.09*finish})">
    <g transform="scale(1.30 1.53)">{@render plate()}</g>
    <g transform="translate(-44 -6)">
      <path d="M-40 3 Q-42 -3 -36 -7 Q-32 -17 -20 -17 Q-12 -23 -3 -20 Q6 -24 16 -18 Q29 -18 33 -10 Q46 -5 40 4 Q34 12 9 13 Q-15 17 -31 10 Q-39 9 -40 3Z" fill="#f2ead4" stroke="#bdb298" stroke-width="1.25" />
      <g transform="translate(0 -3) scale(.71 1.13)">{@render riceBed(1)}</g>
    </g>
  </g>
  {#if leave<1}<g transform="translate({x} {y}) rotate({angle}) scale({panScale}) translate(94 0)" opacity={1-leave}>
    {@render wok(.35)}
    {@render soyPool(-69*tilt,0,65-49*tilt,12-7*tilt,1-ease(p,.33,.74))}
  </g>{/if}
  {#each ingredients as group (group.kind)}
    {#each group.pieces as s (s.i)}
      {@const at=resting(s,group.kind,0)}
      {@const release=.31+.23*(at.x+75)/150+.022*(s.i%3)}
      {@const slide=ease(p,release-.07,release+.09)}
      {@const fall=part(p,release+.09,release+.236)}
      {@const dx=(94+at.x)*(1-slide)*panScale}
      {@const dy=at.y*(1-slide)*panScale}
      {@const destX=158+(37+at.x*.64)*(1+.09*finish)}
      {@const destY=147-18*finish+(-5+at.y*.93)*(1+.09*finish)}
      {@const meat=group.kind==='chicken'}
      {@const size=meat?(s===largestChicken?1.18:.86):group.kind==='shallot'?.81:group.kind==='green'?.83:1}
      <g transform="translate({mix(x+dx*Math.cos(rad)-dy*Math.sin(rad),destX,fall)} {mix(y+dx*Math.sin(rad)+dy*Math.cos(rad),destY,fall*fall)}) rotate({s.angle*.72+angle*(1-fall)}) scale({size*mix(panScale,.98+.09*finish,fall)})">
        {@render morsel(group.kind,s.i,1,0,1)}
        {#if meat || (s.i%3===0 && group.kind!=='nut')}<g transform="translate(1 -3) scale(.74)">{@render fleck(spices[s.i%3],s.i)}</g>{/if}
      </g>
    {/each}
  {/each}
  {#if p>.2 && p<.82}
    {@const stroke=part(p,.23,.74)*2}
    {@const f=stroke-Math.min(1,Math.floor(stroke))}
    {@const sweep=ease(f,.07,.69)}
    <g transform="translate({x} {y}) rotate({angle}) scale({panScale})" opacity={ease(p,.20,.27)-ease(p,.72,.82)}>
      <WoodenSpoon x={mix(139,5,sweep)+134*ease(f,.77,1)} y={-2-29*Math.sin(Math.PI*ease(f,.69,1))} angle={22+24*sweep} />
    </g>
  {/if}
  <g opacity={enter*.7}>{@render steam(113,111-16*finish,p)}</g>
  {#if p>.50}<g opacity={ease(p,.50,.74)}>{@render steam(192,111-18*finish,p+.14)}</g>{/if}
{/snippet}

{#if step===13}{@render serve()}{:else}{@render cookInWok()}{/if}
