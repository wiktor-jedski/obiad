<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { whole } from './PotatoSaladFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fry } from './PoutineFood.svelte';
  let {progress:p}: {progress:number} = $props();
  const id = $props.id();
  const layers = [0,1,2], strips = [0,1,2,3];
  const skinCuts = [22,6,-6,-22], stickCuts = [14,6.6,0,-6.6,-14];
  const plankTop = 'M-42 -1 Q-42 -11 -28 -12 Q-6 -15 26 -11.9 Q41 -11.2 42 -1 Q41 7 26 10 Q-7 12.5 -28 9 Q-40 7.8 -42 -1Z';
  const halfWidth = [0,35,42,39,0];
  const planks = $derived(2*part(p,.035,.32));
  const turn = $derived(ease(p,.33,.51));
  const split = $derived(3*part(p,.53,.925));
  const second = $derived(p>=.42);
  const clock = $derived(second?split:planks);
  const cycle = $derived(Math.min(second?2:1,Math.floor(clock)));
  const f = $derived(clock-cycle);
  const down = $derived(ease(f,.06,.49)-ease(f,.55,.88));
  const cutY = $derived(second ? mix(stickCuts[cycle+1],stickCuts[Math.min(3,cycle+2)],ease(f,.83,1)) : mix(skinCuts[cycle+1],skinCuts[Math.min(2,cycle+2)],ease(f,.83,1)));
  const knifeLift = $derived((ease(p,.31,.375)-ease(p,.46,.535))*60+ease(p,.92,.99)*74);
  function free(time:number,i:number,count:number) { return ease(time-Math.min(i,count-1),.5,.91); }
</script>

<g stroke="#49392c" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  <g transform="translate(0 -14) scale(1 1.1)">{@render board()}</g>
  <!-- Already-cut potatoes at the back of the board; finish the last potato in close-up. -->
  {#each [0,1,2,3] as heap (heap)}
    {#each [0,1,2,3] as i (i)}
      <g transform="translate({74+(heap%2)*37+(i%2)*3} {94+Math.floor(heap/2)*30+i*3.4}) rotate({-21+(i%3)*15+5*heap}) scale(.78)">{@render fry(i+heap,0)}</g>
    {/each}
  {/each}
  <defs>
    <g id="{id}-potato" transform="scale(1.97 1.25)">{@render whole()}</g>
    <path id="{id}-top" d={plankTop}/>
    {#each layers as z (z)}
      <clipPath id="{id}-skin-{z}"><rect x="-49" y={skinCuts[z+1]} width="98" height={skinCuts[z]-skinCuts[z+1]}/></clipPath>
      <g id="{id}-plank-{z}" stroke="#a37746" stroke-width="1.15">
        <use href="#{id}-top" fill={z===0?'#ead598':'#f9e6ac'}/>
        <path d="M-30 -6 q12 -4.5 26 -4 M13 5 q9 .5 15 -1" stroke="#fff0c1" fill="none"/>
      </g>
    {/each}
    {#each strips as i (i)}
      <clipPath id="{id}-stick-{i}"><rect x="-50" y={stickCuts[i+1]} width="100" height={stickCuts[i]-stickCuts[i+1]}/></clipPath>
    {/each}
  </defs>
  <g transform="translate(194 94)">
    {#if turn<1}
      {#each layers as z (z)}
        {@const released=free(planks,z,2)}
        {@const gap=z===0?10:z===1?1:-5}
        <g transform="translate(0 {released*gap*(1-turn)})" opacity={1-turn}>
          <g clip-path="url(#{id}-skin-{z})"><use href="#{id}-potato"/></g>
          {#if z<2 && released>0}<path d="M{-38+z} {skinCuts[z+1]+.3} q36 -1.5 {75-z} 0" fill="none" stroke="#efdba3" stroke-width={3*released}/>{/if}
        </g>
      {/each}
    {/if}
    {#if turn>0}
      {#each layers as z (z)}
        {@const breadth=z===1?1:.925}
        <g opacity={Math.min(1,turn*1.35)} transform="translate({(z-1)*3*turn} {mix((1-z)*15,-2.6*z,turn)}) scale({breadth} {mix(.28,1,turn)})">
          <!-- Each strip is clipped from this fixed slab. A cut through the stack frees three sticks. -->
          {#each strips as i (i)}
            {@const loose=free(split,i,3)}
            {@const spread=loose*((3-i)*8+(2-z)*10+3)}
            <g transform="translate({loose*((z-1)*16+(i-1.5)*2)} {spread}) rotate({loose*((z-1)*11+(i-1.5)*3.5)})">
              {#if loose>0}
                <g transform="translate({.9*loose} {3.3*loose})"><g clip-path="url(#{id}-stick-{i})"><use href="#{id}-top" fill="#c69a62" stroke="#8f693e" stroke-width="1"/></g></g>
              {/if}
              <g clip-path="url(#{id}-stick-{i})"><use href="#{id}-plank-{z}"/></g>
              {#if i<3 && loose>0}
                <path d="M{-halfWidth[i+1]} {stickCuts[i+1]+.5} h{2*halfWidth[i+1]}" fill="none" stroke="#a27e4b" stroke-width={1.1*loose}/>
              {/if}
              {#if i>0 && loose>0}
                <path d="M{-halfWidth[i]} {stickCuts[i]-.3} h{2*halfWidth[i]}" fill="none" stroke="#bd965e" stroke-width={loose}/>
              {/if}
            </g>
          {/each}
        </g>
      {/each}
    {/if}
  </g>
  {#if p<.99}<ChefKnife transform={`translate(${206+7*down} ${94+cutY+13-40*(1-down)-knifeLift}) rotate(-14) scale(1.32)`}/>{/if}
</g>
