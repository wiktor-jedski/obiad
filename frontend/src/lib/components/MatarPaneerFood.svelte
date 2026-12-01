<svelte:options namespace="svg" />
<script module lang="ts">
  import { gravy } from './ChickenHandiFood.svelte';
  import { pea } from './ChickenGratinFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { cube, sauce, garnishedPortion };
  export const cubes=[[-54,-9],[-18,-12],[18,-11],[54,-7],[-54,9],[-18,12],[18,10],[54,8]];
  export const peas=sites(44);
  export const sauceColor='#b14930';
  export const spiceColor='#845334';
  // Cube-local normals, horizontal texture axis and vertical texture axis. The
  // exposed face changes when the turner rolls the cheese, not before contact.
  const faces=[
    [[1,0,0],[0,1,0],[0,0,1]],
    [[0,-1,0],[1,0,0],[0,0,1]],
    [[0,1,0],[-1,0,0],[0,0,1]],
    [[0,0,1],[1,0,0],[0,1,0]],
    [[0,0,-1],[1,0,0],[0,-1,0]]
  ];
  function px(v:number[],c:number,s:number){return v[0]+.43*(c*v[1]-s*v[2])}
  function py(v:number[],c:number,s:number){return -.48*(c*v[1]-s*v[2])-.83*(s*v[1]+c*v[2])}
  function facing(v:number[],c:number,s:number){return .357*v[0]-.83*(c*v[1]-s*v[2])+.48*(s*v[1]+c*v[2])}
</script>

{#snippet cube(sear=0, angle=0, coat=0)}
  {@const c=Math.cos(angle)}
  {@const s=Math.sin(angle)}
  {#each faces as face,j (face)}
    {@const n=face[0]}
    {@const lit=facing(n,c,s)}
    {#if lit>.001}
      {@const u=face[1]}
      {@const v=face[2]}
      {@const crust=sear*(j===4?1:Math.min(1,Math.abs(angle)*.65))}
      {@const light=(s*n[1]+c*n[2]+1)/2}
      <g transform="matrix({px(u,c,s)} {py(u,c,s)} {px(v,c,s)} {py(v,c,s)} {8*px(n,c,s)} {8*py(n,c,s)})">
        <rect x="-8" y="-8" width="16" height="16" rx=".64" fill="hsl({46-11*crust-8*coat} {49+16*crust}% {78+16*light-17*crust-12*coat}%)" stroke="hsl({42-12*sear} 38% {64-19*sear}%)" stroke-width="1.05"/>
        <path d="M-7 -6.7 Q-4 -5.2 -1 -6.2 T6.7 -5.7 M-6.2 -5.9l.3 2" fill="none" stroke="#b67937" stroke-width="2.3" opacity={sear}/>
        <path d="M-5 -2.7q2 -2.7 4 -1.2l2.4 -1.3 2.8 1.8-1 2.1-3.4 .3-2.2 1.8-2.6 -1.3Z M.4 3.2l2 -1.8 3 .6-1.6 2.4-2.1 .2Z" fill="#b87536" opacity={.88*crust} stroke="none"/>
        <path d="m-4.8 2.2 1.5 .4m5.9 3.2 1.4 -.8" stroke="#c8ae7e" fill="none" stroke-width="1.05"/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet sauce(amount:number, simmer=1, water=1, spin=0)}
  {#if amount>0}<g transform="scale({1-.10*simmer+.09*water} {1-.23*simmer+.21*water})">
    {@render gravy(amount,.40+.60*simmer,0,0,.22+.38*simmer,spin)}
    {#if simmer>0}<g transform="scale({Math.sqrt(amount)})" opacity={simmer*(1-.63*water)} fill="none" stroke="#903f2b" stroke-width="1.6"><path d="M-50 -1q12 -5 26 -3M21 7q16 .8 27 -3M-14 -12q8 -1.5 15 -.5"/></g>{/if}
  </g>{/if}
{/snippet}

{#snippet garnishedPortion()}
  <g transform="scale(.49 .65)">{@render sauce(1)}</g>
  {#each peas as a (a.i)}<g transform="translate({38*a.x} {7.8*a.y}) scale(.57)">{@render pea()}</g>{/each}
  {#each cubes as a,i (a)}<g transform="translate({a[0]*.52} {a[1]*.50}) rotate({(i%3-1)*8}) scale(.59)">{@render cube(1,Math.PI,.64)}</g>{/each}
  <path d="m-27 -4 3 -2 3 1 -2 2Zm27 6 2 -2 3 .5 -1 2Zm13 -6 3 -1 2 1 -3 2Z" fill="#569247" stroke="#48773c" stroke-width=".65"/>
{/snippet}
