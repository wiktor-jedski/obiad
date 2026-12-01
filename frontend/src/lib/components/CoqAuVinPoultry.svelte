<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { chicken, joints } from './CoqAuVinFood.svelte';
  import { morsel } from './BeefBourguignonFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const bulbs=Array.from({length:12},(_,i)=>[69+i%4*59,90+Math.floor(i/4)*30]);
  const locations=[[78,102],[134,102],[186,102],[238,103],[71,144],[128,144],[182,144],[244,144]];
</script>

{#snippet peel()}
  {@const t=12*part(p,.035,.94)}
  {@render board()}
  {#each bulbs as b,i (b)}
    {@const open=ease(t-i,.18,.77)}
    <g transform="translate({b[0]} {b[1]}) scale(1.82)">
      {@render morsel('shallot',i,0)}
      {#if open<1}<g transform="rotate(-17) translate({8*open} {-11*open}) rotate({-37*open}) scale(1 {1-.69*open})" opacity={1-ease(t-i,.75,.98)}>
        <path d="M-14 -1q6 -1 9 -6q7 -5 12 -1q6 4 2 10q-4 7 -11 4q-3 -2 -5 -5Z" fill="#b17a50" stroke="#805741" stroke-width="1"/><path d="M-10 -.4q10 -8 16 -4m-13 6q8 7 14 -1m1 -7 4 -2m-4 4 4 1" stroke="#e1ab79" fill="none" stroke-width=".9"/>
      </g>{/if}
    </g>
  {/each}
  {#if p<.98}
    {@const k=Math.min(11,Math.floor(t))}
    {@const f=t-k}
    {@const move=ease(f,.77,1)}
    <g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({mix(bulbs[k][0]-12+16*ease(f,.18,.77),bulbs[Math.min(11,k+1)][0]-12,move)} {mix(bulbs[k][1]-22*(1-ease(f,0,.18))-20*ease(f,.18,.77),bulbs[Math.min(11,k+1)][1]-22,move)}) rotate(-25) scale(.46) translate(48 22)"/></g>
  {/if}
{/snippet}
{#snippet skin(i:number)}
  <path d={i<2?'M-22 1q-2 -10 8 -13q8 -3 15 1q7 6 16 6l1 5q-11 0 -18 9q-8 9 -17 1Z':'M-21 1q3 -6 11 -9q11 -8 21 -3q13 4 9 10q-5 7 -15 9q-12 5 -19 0Z'} fill="#f2d4b0" stroke="#b68d72" stroke-width="1.2"/>
  <path d="M-15 -1q7 -6 13 -4m2 6 6 -2" fill="none" stroke="#fff0cb" stroke-width="1.7"/><path d="m-11 2 .8 0m3 -5 1 -.4m5 7 1 -.4m7 -9 .8 -.3" stroke="#c39f7e" stroke-width="1.5"/>
{/snippet}
{#snippet poultry()}
  {@const dry=step===6}
  {@const t=(dry?4:6)*part(p,.04,.94)}
  {@const k=Math.min(dry?3:5,Math.floor(t))}
  {@const f=t-k}
  <g style="filter: hue-rotate(-45deg)">{@render board()}</g>
  {#if !dry}<g transform="translate(247 55) scale(.61 .87)">{@render plate()}</g>{/if}
  {#each locations as s,i (s)}
    {#if i<6 || dry}
      {@const wiped=dry?ease(t-Math.floor(i/2),.42,.61):0}
      <g transform="translate({s[0]} {s[1]}) rotate({joints[i][2]}) scale(.97)">
        {@render chicken(id,i,0)}
        {#if dry}<path d="M-11 -3q-2 2 -1 4q4 2 4 -1q0 -1 -3 -3Zm11 3q-2 2 -2 4q3 2 4 -.6Z" fill="#f2ebe0" stroke="#bd9f91" stroke-width=".65" opacity={1-wiped}/>{/if}
      </g>
    {/if}
  {/each}
  {#if !dry}
    {#each locations.slice(0,6) as s,i (s)}
      {@const pull=ease(t-i,.19,.81)}
      {@const x=mix(s[0],224+(i%3)*20,pull)}
      {@const y=mix(s[1],50+Math.floor(i/3)*8,pull)-23*Math.sin(Math.PI*pull)}
      <g transform="translate({x} {y}) rotate({joints[i][2]+18*pull}) scale({.97-.46*pull} {.97-.5*pull})">{@render skin(i)}</g>
      {#if k===i && p<.985}<g transform="translate({x-8*(1-pull)} {y-2-22*(1-ease(f,.01,.17))-15*ease(f,.84,1)}) rotate(10) scale(.64)" opacity={ease(f,.01,.1)-ease(f,.89,1)}>{@render tongs(1-ease(f,.04,.19)+ease(f,.81,.9))}</g>{/if}
    {/each}
  {:else if p<.98}
    {@const press=ease(f,.06,.42)-ease(f,.64,.90)}
    {@const pair=locations[k*2]}
    {@const other=locations[k*2+1]}
    {@const next=Math.min(3,k+1)*2}
    {@const shift=ease(f,.78,1)}
    {@const x=mix((pair[0]+other[0])/2,(locations[next][0]+locations[next+1][0])/2,shift)}
    {@const y=mix((pair[1]+other[1])/2,(locations[next][1]+locations[next+1][1])/2,shift)}
    <g transform="translate({x} {y-35+34*press}) rotate({Math.atan2(other[1]-pair[1],other[0]-pair[0])*180/Math.PI}) scale({(Math.hypot(pair[0]-other[0],pair[1]-other[1])+32)/113} {.82-.1*press})" opacity={1-ease(p,.94,.98)}>{@render towel(Math.min(1,(k+ease(f,.42,.6))*.3))}</g>
  {/if}
{/snippet}
{#if step===3}{@render peel()}{:else}{@render poultry()}{/if}
