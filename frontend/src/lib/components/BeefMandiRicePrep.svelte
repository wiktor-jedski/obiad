<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { grains, longGrain } from './CurryRiceWithChickenFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { pot, stream } from './OssobucoFood.svelte';
  import { cover, stock } from './BeefMandiFood.svelte';
  import { bowl, sieve, mix, part, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const drops=[-18,-7,4,15];
</script>

{#snippet grain(i:number,x:number,y:number,a:number,size:number,gold=0)}
  <g transform="translate({x} {y}) rotate({a}) scale({size})">{@render longGrain(i,0,gold)}</g>
{/snippet}
{#snippet pile(x:number,y:number,rx:number,ry:number,level:number,size:number)}
  {#if level>0}<g transform="translate({x} {y}) scale({Math.sqrt(level)})">
    <ellipse rx={rx} ry={ry} fill="#e4d8ac" stroke="#b1a380" stroke-width="1"/>
    {#each grains as s (s.i)}{@render grain(s.i,s.x*rx*.91,s.y*ry*.82,s.angle,size)}{/each}
  </g>{/if}
{/snippet}
{#snippet basin(x:number,y:number)}
  <g transform="translate({x} {y})">
    <ellipse rx="67" ry="13" fill="#b2c2bf" stroke="#677b7a"/><ellipse rx="59" ry="8.5" fill="#8fa6a5" stroke="#c5d4ce" stroke-width="1.3"/>
    <ellipse rx="11" ry="3.8" fill="#627977" stroke="#afc4bf" stroke-width="1.2"/>
    <path d="M-7 0 h14 M-3 -2 v4 M3 -2 v4" fill="none" stroke="#b7c8c0" stroke-width="1.2" />
  </g>
{/snippet}
{#snippet dripping(x:number,y:number,dy:number,a:number)}
  <g fill="#a8d7dc" stroke="none" opacity={a}>
    {#each drops as dx,i (dx)}
      {@const f=(p*8+i*.25)%1}
      <path d="M0 -3.4 Q-4.2 2 0 3.8 Q3.5 2 0 -3.4Z" transform="translate({x+dx} {y+dy*f*f})" opacity={.88-.3*f}/>
    {/each}
  </g>
{/snippet}
{#snippet measure()}
  {@const passes=2*part(p,.01,.98)}
  {@const pass=Math.min(1,Math.floor(passes))}
  {@const f=passes-pass}
  {@const tilt=ease(f,.015,.11)-ease(f,.35,.45)}
  {@const fill=ease(f,.11,.34)}
  {@const exit=ease(p,.65,.76)}
  {@const carry=ease(f,.36,.55)-ease(f,.83,.99)}
  {@const tip=ease(f,.54,.64)-ease(f,.80,.88)}
  {@const empty=ease(f,.63,.80)}
  {@const cupX=mix(211,143,carry)}
  {@const cupY=mix(108,96,carry)-17*Math.sin(carry*Math.PI)}
  <g transform="translate(77 53) scale(.43) translate(-160 -93)">{@render burner(160,180,.32)}{@render pot()}{@render cover(1)}{@render steam(237,88,p)}</g>
  <g transform="translate(116 144) scale(1.02 .95)">{@render sieve()}{@render pile(0,0,49,7,.28+.36*(pass+empty),.62)}</g>
  <g transform="translate({cupX} {cupY}) rotate({-68*tip}) scale(.98) translate(27 25)">
    {@render measuringCup(fill*(1-empty),'#e5d9b1')}
    <clipPath id="{id}-measure"><path d="M-16 -19 H17 L15 19 H-15Z"/></clipPath>
    <g clip-path="url(#{id}-measure)">
      {#each grains as s (s.i)}
        {@const level=fill*(1-empty)}
        {#if s.i<level*grains.length}{@render grain(s.i,-4+s.x*12,18-35*(s.i+.5)/grains.length,s.angle,.47)}{/if}
      {/each}
    </g>
  </g>
  {#if exit<1}
    <g opacity={1-exit} transform="translate({217+12*exit} {58-8*exit}) rotate({-60*tilt})">
      <path d="M-6 0 L0 -10 L25 -12 L38 -9 L40 35 Q21 40 -1 36 L-2 9Z" fill="#c39965" stroke="#795f47"/><path d="M0 -9 l10 5 17 -4 10 1 M29 -6 l3 35 -5 5 M-1 35 l9 -5" fill="none" stroke="#967548" stroke-width="1.4"/>
      <path d="M1 7 l29 -1 v19 H1Z" fill="#f2e7c7" stroke="none"/><text x="15" y="21" text-anchor="middle" fill="#544a38" stroke="none" font-size="12" font-weight="bold" font-family="sans-serif">1 kg</text>
    </g>
  {/if}
  {#each grains.slice(0,28) as s (s.i)}
    {@const pour=part(f,.085+s.i*.006,.16+s.i*.006)}
    {#if pour>0 && pour<1}{@render grain(s.i,mix(217+2*s.x,233+s.x*10,pour),mix(59,145-31*fill,pour*pour),58+s.angle,.68)}{/if}
    {@const g=part(f,.595+s.i*.004,.68+s.i*.004)}
    {#if g>0 && g<1}{@render grain(s.i,mix(143,115+s.x*40,g),mix(96,143+s.y*5,g*g),s.angle+40,.70)}{/if}
  {/each}
{/snippet}

<!-- Same load of basmati moves with the mesh, slides over its lip, and lands in fresh water or measured broth. -->
{#snippet sieveTransfer(rinsing:boolean)}
  {@const into=rinsing?1:part(p,.105,.39)}
  {@const fTip=rinsing?0:ease(p,.015,.11)}
  {@const wash=rinsing?ease(p,.035,.13)-ease(p,.35,.45):0}
  {@const gone=rinsing?0:ease(p,.37,.48)}
  {@const travel=ease(p,.46,.69)}
  {@const tilt=41*ease(p,.68,.78)}
  {@const dump=part(p,.705,.955)}
  {@const leave=ease(p,.94,1)}
  {@const lipX=mix(123+3*Math.sin(p*34)*wash,212,travel)+10*leave}
  {@const lipY=mix(105,83,travel)-13*Math.sin(travel*Math.PI)-8*leave}
  {@const a=tilt*Math.PI/180}
  {@const srcX=lipX-46*Math.cos(a)}
  {@const srcY=lipY-46*Math.sin(a)}
  {@render basin(84,165)}
  {#if rinsing}
    <g transform="translate(231 129) scale(.91 .88)">{@render bowl()}<ellipse rx="62" ry="13" fill="#9dc6cb" stroke="#7aa6a6" stroke-width="1.2"/></g>
    {@render shower(82,38,61,wash)}
  {:else}
    <g transform="translate(225 126) scale(.60) translate(-160 -93)">{@render pot('#776755')}{@render stock(1)}</g>
  {/if}
  {@render dripping(srcX,srcY+29,31,(rinsing?ease(p,.09,.16):ease(p,.13,.20))-ease(p,.45,.57))}
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale(.77 .79) translate(-60 0)" opacity={1-leave}>{@render sieve()}</g>{/if}
  {#if !rinsing && gone<1}
    <g opacity={1-gone} transform="translate({112-8*gone} {55-2*gone}) rotate({29*fTip}) scale(.69 .7) translate(-71 0)">{@render bowl()}
      {#if into<1}<ellipse cx={30*into} rx={63*(1-into)} ry={13*(1-into)} fill="#aacfd1" stroke="none"/>{/if}
    </g>
    {@render stream(112,55,80,104,'#b3d6d6',5.2,ease(p,.10,.15)-ease(p,.34,.40))}
  {/if}
  {#each grains as s (s.i)}
    {@const delay=(s.i%15)*.027}
    {@const fs=rinsing?1:ease(into,delay,delay+.27)}
    {@const ff=rinsing?1:part(into,delay+.27,delay+.59)}
    {@const slide=ease(dump,delay,delay+.29)}
    {@const fall=part(dump,delay+.29,delay+.59)}
    {@const dx=(-46+39*s.x)*(1-slide)}
    {@const dy=5*s.y*(1-slide)}
    {@const meshX=lipX+dx*Math.cos(a)-dy*Math.sin(a)}
    {@const meshY=lipY+dx*Math.sin(a)+dy*Math.cos(a)}
    {@const b=fTip*29*Math.PI/180}
    {@const bx=112+((-47+37*s.x)*Math.cos(b)-5*s.y*Math.sin(b))*(1-fs)}
    {@const by=55+((-47+37*s.x)*Math.sin(b)+5*s.y*Math.cos(b))*(1-fs)}
    {@const tx=rinsing?231+49*s.x:225+45.6*s.x}
    {@const ty=rinsing?129+8*s.y:126+9*s.y}
    <g opacity={1-(rinsing?.09:.21)*fall}>
      {@render grain(s.i,mix(bx,mix(meshX,tx,fall),ff),mix(by,mix(meshY,ty,fall*fall),ff*ff),s.angle+tilt*(1-fall),.79-.04*fall,rinsing?0:.23*fall)}
    </g>
  {/each}
  {#if rinsing}<path d="M186 128 q9 -4 18 -4 m43 12 q18 -1 26 -6" stroke="#dbede6" fill="none" stroke-width="1.5"/>{/if}
{/snippet}
{#if step===10}{@render measure()}{:else if step===11 || step===15}{@render sieveTransfer(step===11)}{/if}
