<svelte:options namespace="svg" />

<script lang="ts">
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { roller } from './PierogiDough.svelte';
  import { cracker, crumb } from './BakedChickenBreastsWithCrackersFood.svelte';
  let {progress:p,id}:{progress:number;id:string}=$props();
  const crackers=[[-55,-19,-8],[0,-19,5],[55,-18,-4],[-56,19,3],[0,20,-7],[55,20,8]];
  const splits=['M-27 -20H2L-3 -7 2 0 -12 4 -27 1Z','M2 -20H27V2L14 -2 2 0 -3 -7Z','M-27 1 -12 4 2 0 0 8 4 20H-27Z','M2 0 14 -2 27 2V20H4L0 8Z'];
  const pieces=Array.from({length:22},(_,i)=>({x:(i%6-2.5)*7.9+Math.sin(i*17)*3,y:(Math.floor(i/6)-1.5)*7.3+Math.cos(i*31)*2.5}));
  const forward=$derived(ease(p,.08,.54));
  const backward=$derived(ease(p,.56,.90));
  const rollY=$derived(68+86*(forward-backward));
</script>

{@render board()}
<defs>{#each splits as d,i (d)}<clipPath id="{id}-corner{i}"><path {d}/></clipPath>{/each}</defs>
<!-- A double zipper and folded transparent seams leave the food visible inside the bag. -->
<path d="M65 64 Q159 60 255 65 L250 153 Q246 166 232 166 L78 166 Q65 165 68 155Z" fill="#d5ebe1" fill-opacity=".36" stroke="#98bdbe" stroke-width="2.2"/>
{#each crackers as c,i (c)}
  {@const y=117+c[1]}
  {@const crack=ease(68+86*forward,y-11,y+10)}
  {@const crushed=ease(86*backward,154-y-11,154-y+11)}
  <g transform="translate({160+c[0]} {y}) rotate({c[2]})">
    {#if crushed<1}<g opacity={1-crushed}>
      {#each splits as d,j (d)}
        <g transform="translate({(j%2?2.3:-2.3)*crack} {(j<2?-1.6:1.6)*crack}) rotate({(j%2?4:-4)*crack})">
          <g clip-path="url(#{id}-corner{j})">{@render cracker()}</g>
        </g>
      {/each}
    </g>{/if}
    {#if crushed>0}<g opacity={crushed}>
      {#each pieces as b,j (b)}<g transform="translate({b.x*(1+.11*crushed)} {b.y*(1+.16*crushed)}) rotate({j*31+i*25}) scale({.77+((i+j)%4)*.36})">{@render crumb(i+j)}</g>{/each}
    </g>{/if}
  </g>
{/each}
<path d="M65 64 Q157 60 255 65 L250 153 Q247 165 233 166 L78 166 Q67 165 68 155Z" fill="#f1ffff" fill-opacity=".09" stroke="#9ab4b4" stroke-width="1.7"/>
<path d="M66 70 Q156 66 254 70 M67 74 Q155 71 253 74" fill="none" stroke="#5d9fa1" stroke-width="2.3"/>
<rect x="233" y="65" width="13" height="10" rx="2.3" fill="#8ac0bb" stroke="#4f8e93"/>
<path d="M73 80 77 103 M247 143 242 155 223 160 M74 151 81 158 93 161" stroke="#eef7e9" fill="none" stroke-width="2"/>
{#if p<.99}<g transform="translate(160 {rollY-32*(1-ease(p,0,.08))-46*ease(p,.90,.99)}) scale(1.17 .92)" opacity={1-ease(p,.91,.99)}>
  {@render roller()}
  <path d="M-48 {mix(-6,6,(1-Math.cos((forward-backward)*8*Math.PI))/2)} q18 -2 34 -1" stroke="#b68150" stroke-width="1.4" fill="none"/>
</g>{/if}
