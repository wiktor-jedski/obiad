<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board,part,ease,mix } from './ZucchiniKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const first=$derived(ease(p,.080,.123));
  const last=$derived(ease(p,.190,.24));
  const upright=$derived(ease(p,.23,.297));
  const cutSites = [100,119,132,146,159,173,184];
  const cutX = $derived(cutSites[Math.min(6, Math.floor(6*part(part(p,.58,.98),.34,1)+.5))]);
</script>

{#snippet bulb()}
  <path d="M143 83q1 -9 -6 -16l5 2 3 -8 3 6 6 -4q-5 11 -2 19Q153 89 166 96C194 113 190 139 168 145Q158 148 150 148Q127 150 113 136Q99 120 117 103Q130 91 138 88Z" fill="#c68c52" stroke="#805139" />
  <path d="M142 87q-25 34 -12 54m16 -51q-12 30 -4 54m11 -55q22 30 9 53m5 -43q17 19 10 30" fill="none" stroke="#e9b474" stroke-width="2.4" />
  <path d="M141 146l-5 7m10 -7 -3 10m7 -9 2 8m2 -9 6 6" stroke="#9b7049" stroke-width="1.7" fill="none" />
{/snippet}

{@render board()}
{#if p<.31}
  <defs>
    <g id="{id}-bulb">{@render bulb()}</g>
    <clipPath id="{id}-stem"><rect x="99" y="58" width="95" height="24" /></clipPath>
    <clipPath id="{id}-root"><rect x="99" y="144" width="95" height="17" /></clipPath>
    <clipPath id="{id}-body"><rect x="99" y="82" width="95" height="62" /></clipPath>
  </defs>
  <g transform="rotate({90*(1-upright)} 148 115)" opacity={1-ease(p,.293,.31)}>
    <use href="#{id}-bulb" clip-path="url(#{id}-body)" />
    <g transform="translate({8*first} {-22*first}) rotate({-17*first} 148 82)"><use href="#{id}-bulb" clip-path="url(#{id}-stem)" /></g>
    <g transform="translate({-5*last} {20*last}) rotate({23*last} 148 144)"><use href="#{id}-bulb" clip-path="url(#{id}-root)" /></g>
    {#if first>0}<path d="M143 82q4 -2 9 0" stroke="#eed8ac" fill="none" stroke-width="2.4" />{/if}
    {#if last>0}<path d="M133 144q14 4 29 0" stroke="#eed8ac" fill="none" stroke-width="2.4" />{/if}
  </g>
  {#if p<.245}
    {@const move=ease(p,.126,.152)}
    {@const down=ease(p,.025,.080)-ease(p,.096,.125)+ease(p,.153,.190)-ease(p,.208,.24)}
    <g opacity={1-ease(p,.218,.245)}><ChefKnife transform="translate({mix(181,119,move)} {mix(78,128,down)}) rotate(-98) scale(.66) translate(48 22)" /></g>
  {/if}
{/if}
{#if p>.292}
  <!-- Keep the two trimmed surfaces flat while the shared peel and dice actions proceed. -->
  <mask id="{id}-trimmed">
    <rect width="320" height="200" fill="white" stroke="none" />
    <rect x={Math.max(137,cutX)} y="70" width={Math.max(0,158-Math.max(137,cutX))} height="12" fill="black" stroke="none" />
    <rect x={Math.max(130,cutX)} y="144" width={Math.max(0,165-Math.max(130,cutX))} height="9" fill="black" stroke="none" />
  </mask>
  <g mask="url(#{id}-trimmed)" opacity={ease(p,.292,.31)}>
    {#if p<.58}<OnionPrep action="peel" progress={part(p,.307,.555)} />
    {:else}<OnionPrep action="dice" progress={part(p,.58,.98)} />{/if}
  </g>
{/if}
