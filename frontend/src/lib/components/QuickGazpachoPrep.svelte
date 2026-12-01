<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BellPepper from './ChiliConCarnePepper.svelte';
  import GarlicPress from './ChiliConCarnePrep.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress:p }: {step:number; progress:number} = $props();
  const id = $props.id();
  const edges = [-64,-43,-31,-16,-1,14,30,49];
  const centres = [-8,-5,-1,3,5,4];
  const radii = [5.1,6.6,6.7,5.8,4.2,2.8];
  const skins = [
    'M9 -26 Q4 -18 -8 -12 Q-20 -4 -14 5 Q-11 11 -5 10 Q5 -2 9 -26Z',
    'M9 -26 Q19 -14 13 -1 Q7 9 -5 10 Q5 -1 9 -26Z'
  ];
</script>

{#snippet peppers()}
  {@const change = ease(p,.51,.60)}
  {@const cuts = 6*part(p,.59,.965)}
  {@const n = Math.min(5,Math.floor(cuts))}
  {@const f = cuts-n}
  <g transform="translate({mix(100,75,change)} 123) scale({mix(.69,.49,change)}) translate(-160 -122)">
    <BellPepper progress={part(p,0,.53)} />
  </g>
  <g transform="translate({mix(253,228,change)} 126) scale({mix(.428,.593,change)}) translate(-160 -122)">
    {@render board()}
    <g transform="translate(176 123) scale(1.48)">
      <defs><g id="{id}-pod">{@render chilli(false)}</g></defs>
      {#each edges.slice(0,-1) as left,i (left)}
        {@const released = ease(cuts,Math.min(i,5)+.52,Math.min(i,5)+.77)}
        {@const gap = -3.2*Math.max(0,Math.floor(Math.min(cuts,5.999)) + ease(f,.52,.77) - i)}
        {@const dx = i===6 ? 4*released : gap-(i===0?8*released:0)}
        {@const dy = (i===0?-12:i%2?3:-3)*released}
        <clipPath id="{id}-chilli-{i}"><rect x={left} y="-23" width={edges[i+1]-left} height="40" /></clipPath>
        <g transform="translate({dx} {dy})">
          <use href="#{id}-pod" clip-path="url(#{id}-chilli-{i})" />
          {#if i>0}
            {@const face = ease(cuts,i-1+.52,i-1+.77)}
            {#if face>0}<g transform="translate({left+.8} {centres[i-1]}) scale({face} 1)">
              <ellipse rx="2.3" ry={radii[i-1]} fill="#e99b67" stroke="#a74b32" stroke-width=".8" />
              <ellipse rx="1.05" ry={radii[i-1]*.6} fill="#9d422e" stroke="none" />
              {#if i<5}<ellipse cy="1.3" rx=".9" ry="1.4" fill="#f5d399" stroke="none" />{/if}
            </g>{/if}
          {/if}
        </g>
      {/each}
      {#if p>=.55 && p<.995}
        {@const x = mix(edges[n+1],edges[Math.min(6,n+2)],ease(f,.83,1))}
        {@const down = ease(f,.10,.53)-ease(f,.64,.83)}
        <g opacity={ease(p,.55,.59)-ease(p,.965,.995)}><ChefKnife transform={`translate(${x} ${centres[n]-24+32*down}) rotate(-105) scale(.51) translate(48 22)`} /></g>
      {/if}
    </g>
  </g>
{/snippet}

{#snippet peel()}
  {@render board()}
  <g transform="translate(155 127) scale(1.62)">
    {@render garlic()}
    {#each skins as d,k (d)}
      {@const t = part(p,k*.47,.47+k*.47)}
      {@const curl = ease(t,.19,.77)}
      {@const flat = ease(t,.76,.98)}
      {@const side = k===0?-1:1}
      <g transform="translate({side*(22*curl+14*flat)} {-17*curl+23*flat}) rotate({side*(48*curl+14*flat)}) scale(1 {1-.38*curl})">
        <path {d} fill={k?'#dbc0ac':'#c6a792'} stroke="#a0826a" stroke-width="1.2" />
        <path d={k?'M10 -20q4 12 -3 20':'M3 -16q-14 9 -13 14'} fill="none" stroke="#f1dcc7" stroke-width="1" />
      </g>
    {/each}
    {#each [-1,1] as side,k (side)}
      {@const t = part(p,k*.47,.47+k*.47)}
      {#if p>=k*.47 && t<1}
        {@const curl = ease(t,.19,.77)}
        {@const reach = ease(t,0,.19)-ease(t,.76,.99)}
        {@const x = (k?7:-9)+side*(22*curl+12*(1-reach))}
        {@const y = (k?-11:-3)-17*curl-19*(1-reach)}
        <g opacity={(k===0?1:ease(t,0,.13))*(1-ease(t,.78,1))}><ChefKnife transform={`translate(${x} ${y}) rotate(${-31+14*side*curl}) scale(.53) translate(48 22)`} /></g>
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet juice()}
  {@const lower = ease(p,.06,.29)}
  {@const turn = part(p,.29,.80)*3}
  {@const pressure = Math.sin(Math.PI*turn)**2}
  {@const yieldJuice = (Math.min(2,Math.floor(turn))+ease(turn-Math.min(2,Math.floor(turn)),.10,.65))/3}
  {@const lift = ease(p,.805,.98)}
  {@const cx = 155-55*(1-lower)+58*lift}
  {@const cy = 93-41*(1-lower)-33*lift+7*pressure}
  <g transform="translate(155 135) scale(1.55)">
    {@render measuringCup(.36*yieldJuice,'#cccf7e')}
    <path d="M-24 -23 Q0 -29 23 -23 L20 -19 Q0 -15 -20 -19Z" fill="#a4bcba" stroke="#647d7d" stroke-width="1.2" />
    <ellipse cy="-23.4" rx="23" ry="4.5" fill="#d5e0d7" stroke="#718a88" stroke-width="1.2" />
    <path d="M-12 -23 Q-10 -34 -3 -41 Q0 -44 3 -40 Q10 -33 12 -23 Q0 -18 -12 -23Z" fill="#b2cac4" stroke="#637c79" stroke-width="1.3" />
    <path d="M-7 -23Q-6 -33 0 -41 M0 -22Q2 -34 1 -40 M7 -23Q6 -33 2 -39 M-20 -23l4 1 M16 -23l4 -.6" fill="none" stroke="#f0f3db" stroke-width="1.3" />
    {#if turn>0 && turn<3}
      {#each [-5,2,7] as dx,i (dx)}
        {@const drop = (turn*2+i*.33)%1}
        <ellipse cx={dx} cy={mix(-17,18-13.68*yieldJuice,drop*drop)} rx=".96" ry="1.9" fill="#d2d27f" stroke="none" opacity={Math.sin(Math.PI*drop)*(.42+.58*pressure)} />
      {/each}
    {/if}
  </g>
  <g transform="translate({cx} {cy}) rotate({-17*(1-lower)+8*Math.sin(2*Math.PI*turn)-18*lift}) scale(1.19 {1.19-.26*pressure-.12*lift})">
    {#if lower<.5}
      <g transform="scale(1 {1-2*lower})">{@render limeHalf()}</g>
    {:else}
      <g transform="scale(1 {2*lower-1})"><path d="M-21 1 Q-23 -10 -15 -18 Q-5 -27 8 -22 Q20 -19 22 -6 L21 1 Q0 9 -21 1Z" fill="#79a244" stroke="#4b703c" /><path d="M-21 1Q0 8 21 1" fill="none" stroke="#d7df93" stroke-width="2.6" /><path d="M-14 -10 q4 -7 10 -8 M12 -12l2 3" fill="none" stroke="#b2ca72" stroke-width="2.1" /></g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render peppers()}
{:else if step===2}{@render peel()}
{:else if step===3}<GarlicPress step={6} progress={p} />
{:else if step===4}{@render juice()}{/if}
