<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { morsel, crystals, mill } from './IrishStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const eye='M-5 -22Q9 -31 25 -27Q44 -29 56 -18Q68 -8 60 8Q55 21 41 22Q27 29 10 23Q-5 24 -7 13Q-10 5 -5 -5Z';
  const fillet='M-16 -9Q-25 -14 -34 -7Q-44 -4 -43 7Q-42 17 -30 20Q-21 25 -13 18Q-10 14 -14 5Z';
  const bone='M-39 -18Q-42 -24 -34 -26L-18 -24Q-13 -27 -7 -28L2 -27Q7 -24 2 -21L-5 -18Q-8 -8 -9 -1L-7 12Q-5 16 -9 21L-15 20Q-17 16 -15 10L-17 -9Q-19 -16 -25 -15L-35 -14Z';
  const fat='M-5 -22Q9 -31 25 -27Q44 -29 56 -18Q63 -13 62 -2Q64 -8 65 -14Q63 -23 52 -28Q42 -35 24 -34Q6 -37 -7 -28Z';
  const lanes=[[0,1],[0,1,2,3]];
  const blocks=[{x:153.1,y:127.9,s:1.30,xs:[-45,-28,-10],ys:[-15,25]}, {x:164.8,y:130.5,s:1.30,xs:[-10,25,65],ys:[-32,0,31]}];
  const cubes=[[64,135],[102,138],[174,95],[231,94],[174,143],[233,143]];
  const makePath=(points:number[][],t:number)=>{const u=(points.length-1)*Math.min(.999999,t),k=Math.floor(u);return [mix(points[k][0],points[k+1][0],u-k),mix(points[k][1],points[k+1][1],u-k)];};
  const seams=[[[2,-22],[-5,-18],[-8,-7],[-9,-1],[-7,12],[-9,21]],[[-39,-17],[-32,-15],[-25,-15],[-19,-14],[-16,-8],[-14,5],[-13,17]],[[-5,-22],[9,-27],[23,-27],[37,-26],[49,-23],[56,-18],[61,-10]]];
</script>

{#snippet meat(small:boolean)}
  <path d={small?fillet:eye} fill={small?'#bc716c':'#bf6661'} stroke="#854b47" stroke-width="1.7"/>
  {#if small}<path d="M-38 0q5 -7 14 -7m-12 18q7 6 13 3" fill="none" stroke="#dd9790" stroke-width="1.7"/>
  {:else}<path d="M0 -16q10 -8 20 -7m9 0q10 -2 17 4M-2 17q11 6 21 1m17 1q8 0 14 -5" fill="none" stroke="#e19389" stroke-width="2.5"/><path d="M2 5q11 -12 23 -10q8 2 14 -4m-19 18q12 -10 19 -8l7 -3" fill="none" stroke="#ecc0a8" stroke-width="2.15"/>{/if}
{/snippet}
{#snippet debone()}
  {@const t=3*part(p,.035,.94)}
  {@const first=ease(t,.73,.96)}
  {@const second=ease(t,1.73,1.97)}
  {@const trimmed=ease(t,2.73,2.98)}
  {@const ex=10*first+6*second}
  {@const ey=5*first}
  {@render board()}
  <!-- Bone, fat cap, loin eye and tenderloin have separate, adjoining contours. -->
  <g transform="translate(144 124) scale(1.30)">
    <g transform="translate({7*second} {3*second})">{@render meat(true)}</g>
    <g transform="translate({ex} {ey})">{@render meat(false)}
      <g transform="translate({3*trimmed} {-7*trimmed}) rotate({-4*trimmed} 25 -27)"><path d={fat} fill="#f2dcbc" stroke="#ad917a" stroke-width="1.3"/><path d="M0 -27q12 -5 22 -4m10 .2q14 -.5 23 7" fill="none" stroke="#fff1d6" stroke-width="1.8"/></g>
    </g>
    <g transform="translate({-30*second} 0) rotate({-8*second})"><path d={bone} fill="#e2d4b8" stroke="#a28a70" stroke-width="1.45"/><path d="M-35 -21l13 1q6 0 10 -2m-1 6q.4 15 1 27" fill="none" stroke="#fbedd5" stroke-width="2.9"/><path d="M-33 -20l6 1m21 -5 3 -.2m-9 39 1 3" fill="none" stroke="#bca087" stroke-width="2"/></g>
    {#if t<3}
      {@const k=Math.floor(t)}
      {@const f=t-k}
      {@const at=makePath(seams[k],part(f,.07,.74))}
      <g opacity={ease(f,0,.07)-ease(f,.80,1)}><ChefKnife transform="translate({at[0]+(k===2?ex:0)} {at[1]+(k===2?ey:0)-13*(1-ease(f,0,.07)+ease(f,.78,1))}) rotate({k===2?-171:-79-10*f}) scale(.55) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#snippet dice()}
  {@const time=3*part(p,.035,.94)}
  {@render board()}
  {#each blocks as b,i (b)}
    <defs><g id="{id}-muscle{i}">{@render meat(i===0)}</g></defs>
    {#each lanes[i] as j (j)}
      {@const c=j%2}
      {@const r=Math.floor(j/2)}
      {@const split=i===1?ease(time,1.73,1.94):0}
      {@const dy=(r===1?5:-3)*split}
      {@const cx=(b.xs[c]+b.xs[c+1])/2}
      {@const cy=(b.ys[r]+b.ys[r+1])/2}
      {@const contact=i===0?.73:2+.1+.63*(b.ys[r+1]+dy+40)/84}
      {@const free=ease(time,contact,contact+.17)}
      {@const n=i===0?j:2+j}
      <clipPath id="{id}-cube{n}"><rect x={b.xs[c]} y={b.ys[r]} width={b.xs[c+1]-b.xs[c]} height={b.ys[r+1]-b.ys[r]}/></clipPath>
      <g transform="translate({mix(b.x+b.s*cx,cubes[n][0],free)} {mix(b.y+b.s*(cy+dy),cubes[n][1],free)})">
        {#if free<1}<g transform="scale({b.s}) translate({-cx} {-cy})" opacity={1-free}><g clip-path="url(#{id}-cube{n})"><use href="#{id}-muscle{i}"/></g></g>{/if}
        {#if free>0}<g transform="rotate({(n%3-1)*6}) scale({i===0?1.00:1.24})" opacity={free}>{@render morsel('lamb',n,0)}</g>{/if}
      </g>
    {/each}
  {/each}
  {#if time<3}
    {@const k=Math.floor(time)}
    {@const f=time-k}
    {@const b=k===0?blocks[0]:blocks[1]}
    {@const u=part(f,.1,.73)}
    {@const x=k===1?mix(-14,68,u):k===0?-28:25}
    {@const y=k===1?0:k===0?mix(-19,25,u):mix(-40,44,u)}
    <g opacity={ease(f,0,.09)-ease(f,.8,1)}><ChefKnife transform="translate({b.x+b.s*x} {b.y+b.s*y-15*(1-ease(f,0,.09)+ease(f,.78,1))}) rotate({k===1?-159:-102}) scale(.62) translate(48 22)"/></g>
  {/if}
{/snippet}
{#snippet season()}
  {@const salt=part(p,.015,.47)}
  {@const pepper=part(p,.48,.96)}
  {@render board()}
  {#each cubes as at,i (at)}
    <g transform="translate({at[0]} {at[1]}) rotate({(i%3-1)*6}) scale({i<2?1:1.24})">{@render morsel('lamb',i,0)}</g>
  {/each}
  {@render crystals(salt,149,74,119,82,false,cubes)}{@render mill(pepper,153,75,119,82,cubes)}
{/snippet}
{#if step===11}{@render debone()}{:else if step===12}{@render dice()}{:else if step===13}{@render season()}{/if}
