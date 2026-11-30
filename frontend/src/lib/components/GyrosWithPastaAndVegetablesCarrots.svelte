<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { ease, part, mix, board } from './ZucchiniKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const columns=[-3,45,91,143];
  const bands=[[-18,0,18],[-18,-3,4,18],[-18,-7,0,7,18]];
  const offsets=[0,1,3];
  const strokes=[{c:0,y:0},{c:1,y:-3},{c:1,y:4},{c:2,y:-7},{c:2,y:0},{c:2,y:7}];
  const peeling=$derived(2*part(p,.018,.22));
  const cross=$derived(2*part(p,.51,.638));
  const lengthwise=$derived(6*part(p,.65,.966));
</script>

{@render board()}
<defs><g id="{id}-root">{@render carrot()}</g><clipPath id="{id}-skin"><path d={carrotShape} /></clipPath></defs>
<g transform="translate(88 122)">
  {#each bands as limits,c (limits)}
    {@const open1=ease(cross,.55,.88)}
    {@const open2=ease(cross,1.55,1.88)}
    {@const dx=c===0?-12*open1:c===2?12*open2:0}
    {#each limits.slice(0,-1) as low,r (low)}
      {@const last=limits.length-2}
      <!-- A finished stick moves away; the rest of each section stays at its original width. -->
      {@const released=r<last ? ease(lengthwise,offsets[c]+r+.69,offsets[c]+r+.96) : 0}
      {@const dy=-5.4*(last-r)*released}
      <clipPath id="{id}-stick{c}-{r}"><rect x={columns[c]} y={low} width={columns[c+1]-columns[c]} height={limits[r+1]-low} /></clipPath>
      <g transform="translate({dx} {dy})"><g clip-path="url(#{id}-stick{c}-{r})">
        <use href="#{id}-root" />
        {#if p<.22}<g clip-path="url(#{id}-skin)">
          {#each [0,1] as side (side)}
            {@const peeled=ease(peeling-side,.08,.72)}
            <rect x="-2" y={side ? 0 : -18} width={142*(1-peeled)} height="18" fill="#d8843e" stroke="none" />
          {/each}
        </g>{/if}
        {#if r>0}<path d="M{columns[c]} {low+.6} H{columns[c+1]}" clip-path="url(#{id}-skin)" fill="none" stroke="#d27b34" stroke-width="1.3" opacity={ease(lengthwise,offsets[c]+r-1+.69,offsets[c]+r-1+.96)} />{/if}
      </g></g>
    {/each}
  {/each}
  {#if p<.30}
    {#each [0,1] as s (s)}
      {@const f=peeling-s}
      {@const lift=ease(f,.08,.72)}
      {@const loose=ease(f,.70,.97)}
      {#if lift>0}<path transform="translate({-5*loose} {18*loose})" d="M{136-135*lift} {s*7-4} q{23*lift} {-11*lift} {31*lift} {1*lift} t{35*lift} {2*lift}" fill="none" stroke="#c17535" stroke-width="3.3" opacity={1-ease(p,.23,.29)} />{/if}
    {/each}
  {/if}
  {#if p<.239}
    {@const n=Math.min(1,Math.floor(peeling))}
    {@const f=peeling-n}
    <g transform="translate({136-135*(ease(f,.08,.72)-ease(f,.78,1))} {-7+7*n-14*Math.sin(Math.PI*ease(f,.78,1))}) rotate(7) scale(1.05)" opacity={1-ease(p,.22,.239)}>{@render peeler()}</g>
  {/if}
</g>
{#if p>.23 && p<.50}
  {@const water=ease(p,.239,.257)-ease(p,.352,.376)}
  {@const x=102+108*ease(p,.24,.348)}
  {@const pat=ease(p,.386,.421)-ease(p,.461,.493)}
  {#if p<.38}<g opacity={ease(p,.23,.24)-ease(p,.365,.38)}>{@render shower(x,49,61,water)}</g>{/if}
  {#each [0,1,2,3,4,5] as i (i)}
    {@const wet=ease(p,.245+i*.015,.263+i*.015)*(1-ease(p,.412+i*.003,.435+i*.003))}
    <path d="M0 -3 q4 5 0 6 q-4 -1 0 -6Z" transform="translate({110+i*18} {121+(i%2?3:-2)})" fill="#b2d8d9" stroke="#7aa9ad" stroke-width=".8" opacity={wet} />
  {/each}
  {#if p>.378}<g transform="translate({153+15*ease(p,.42,.46)} {80+39*pat}) rotate(3) scale(1.26 1.07)" opacity={ease(p,.378,.397)-ease(p,.473,.497)}>{@render towel(ease(p,.416,.45))}</g>{/if}
{/if}
{#if p>=.505 && p<.646}
  {@const k=Math.min(1,Math.floor(cross))}
  {@const f=cross-k}
  {@const down=ease(f,.05,.55)-ease(f,.61,.85)}
  <g opacity={ease(p,.505,.518)-ease(p,.633,.646)}><ChefKnife transform={`translate(${88+mix(columns[k+1],columns[Math.min(k+2,2)],ease(f,.85,1))} ${99+39*down}) rotate(-104) scale(.60) translate(48 22)`} /></g>
{:else if p>=.645 && p<.983}
  {@const k=Math.min(5,Math.floor(lengthwise))}
  {@const f=lengthwise-k}
  {@const cut=strokes[k]}
  {@const sectionX=88+(cut.c-1)*12}
  {@const bladeY=122+cut.y}
  <g opacity={ease(p,.645,.656)-ease(p,.958,.983)}><ChefKnife transform={`translate(${sectionX+mix(columns[cut.c]+1,columns[cut.c+1],ease(f,.06,.69))} ${bladeY-15*(1-ease(f,0,.06))-17*ease(f,.74,.96)}) scale(-.50 .50) translate(48 22)`} /></g>
{/if}
