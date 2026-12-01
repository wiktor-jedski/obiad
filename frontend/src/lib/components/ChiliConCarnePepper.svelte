<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import CorePepper from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pepperInterior } from './RatatouilleFood.svelte';
  let {progress:p}: {progress:number}=$props();
  const id=$props.id();
  const bands=[-38,-9,10,37];
  const ends=[-56,-15,17,60];
  const halves=[0,1];
  const cuts=[0,1,2];
  const arrange=$derived(ease(p,.34,.44));
  const face=$derived(Math.cos(Math.PI*arrange));
  const width=$derived(mix(.9765,.91,arrange));
  const slice=$derived(part(p,.44,.715)*4);
  const chop=$derived(part(p,.735,.96)*4);
  const cx=(h:number)=>mix(145,99+119*h,arrange);
  const cy=(h:number)=>mix(117+(2*h-1)*23.8*1.05,123,arrange);
</script>

<!-- Keep the coring scene mounted so its clip paths survive the loop rewind. -->
{#if p>=.34}{@render board()}{/if}
<clipPath id="{id}-discard"><ellipse cx="261" cy="114" rx="41" ry="17" /></clipPath>
<g transform="translate({94*arrange} {-24*arrange})" opacity={1-arrange} display={arrange===1?'none':undefined}>
  <g clip-path={p<.34?undefined:`url(#${id}-discard)`}>
    <CorePepper step={3} progress={part(p,0,.34)} />
  </g>
</g>
{#if p>=.34}
  <defs>
    <g id="{id}-wall">
      {#if face>=0}
        {@render pepperInterior(id,1,1)}
      {:else}
        <g transform="scale(1 -1)">
          <path d="M-48 -7 C-51 -25 -39 -34 -25 -27 Q-16 -21 -5 -25 C11 -29 23 -21 37 -21 Q55 -20 54 -5 Q52 1 54 7 C59 24 43 31 28 27 Q15 25 4 30 Q-7 34 -19 26 Q-44 35 -49 17 Q-53 7 -48 -7Z" fill="#d45740" stroke="#92392f" />
          <path d="M-41 -11 Q-36 -22 -23 -18 M-11 0 Q7 -9 24 -5 M28 13 Q38 16 45 9" fill="none" stroke="#ef8660" stroke-width="3" />
        </g>
      {/if}
    </g>
  </defs>
  {#each halves as h (h)}
    {@const first=ease(slice,2*h+.68,2*h+.92)}
    {@const second=ease(slice,2*h+1.68,2*h+1.92)}
    <g transform="translate({cx(h)} {cy(h)}) scale({width} {.756*Math.abs(face)})">
      {#each cuts as row (row)}
        {@const gap=row===0?-8*first:row===1?2*first-2*second:8*second}
        {@const left=ease(chop,2*h+.28+.13*row,2*h+.53+.13*row)}
        {@const right=ease(chop,2*h+1.28+.13*row,2*h+1.53+.13*row)}
        {#each cuts as col (col)}
          {@const release=col===0?left:right}
          {@const turn=((row+2*col+h)%3-1)*7*release}
          <clipPath id="{id}-piece-{h}-{row}-{col}"><rect x={ends[col]} y={bands[row]} width={ends[col+1]-ends[col]} height={bands[row+1]-bands[row]} /></clipPath>
          <g transform="translate({col===0?-7*left:col===1?2*left-2*right:7*right} {gap}) rotate({turn} {(ends[col]+ends[col+1])/2} {(bands[row]+bands[row+1])/2})">
            <g clip-path="url(#{id}-piece-{h}-{row}-{col})">
              <use href="#{id}-wall" />
              <!-- Add the bright cut face only where the blade has actually passed. -->
              {#if row>0}<path d="M-36 {bands[row]+1} Q0 {bands[row]+2} 41 {bands[row]+1}" fill="none" stroke="#ec996b" stroke-width="1.7" opacity={row===1?first:second} />{/if}
              {#if col>0}<path d="M{ends[col]+1} {Math.max(-17,bands[row]+2)} v{Math.max(0,Math.min(17,bands[row+1]-2)-Math.max(-17,bands[row]+2))}" fill="none" stroke="#ec996b" stroke-width="1.7" opacity={col===1?left:right} />{/if}
            </g>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p>=.427 && p<.726}
    {@const n=Math.min(3,Math.floor(slice))}
    {@const f=slice-n}
    {@const travel=ease(f,.11,.68)}
    {@const retreat=ease(f,.69,.88)}
    {@const h=Math.floor(n/2)}
    {@const direction=h===0?1:-1}
    {@const x=cx(h)+direction*width*mix(56,-53,travel)}
    {@const y=cy(h)+.756*bands[n%2+1]-20*(1-ease(f,0,.11))-25*retreat}
    <g opacity={ease(f,0,.08)-ease(f,.89,1)}><ChefKnife transform={`translate(${x} ${y}) scale(${direction*.53} .53) translate(48 22)`} /></g>
  {:else if p>=.726 && p<.985}
    {@const n=Math.min(3,Math.floor(chop))}
    {@const f=chop-n}
    {@const across=ease(f,.86,1)}
    {@const next=Math.min(3,n+1)}
    {@const xOn=(i:number)=>cx(Math.floor(i/2))+ends[i%2+1]*width}
    {@const down=ease(f,.08,.58)-ease(f,.63,.86)}
    <g opacity={ease(p,.726,.736)*(1-ease(p,.96,.985))}><ChefKnife transform={`translate(${mix(xOn(n),xOn(next),across)} ${94+61*down}) rotate(-106) scale(.63) translate(48 22)`} /></g>
  {/if}
{/if}
