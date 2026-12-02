<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dressing } from './SteakVietnameseNoodleSaladFood.svelte';
  export { sections, spear, piece, dip, batter, mound, sesame, chilli };
  export const bits=sites(22);
  export const seeds=sites(27);
  const crowns=[[14,-12,.72],[27,14,.82],[31,-14,.91],[42,6,.86],[48,-4,1]];
  const buds=[[-5,1],[-4,-3],[0,-5],[4,-4],[7,0],[3,2],[0,-1],[-1,4]];
  const leaves=[[-18,-1,-31,.9],[-8,2,34,.74],[12,0,-18,.61]];
  const stalk='M-60 -3.2 Q-32 -4 -7 -3 Q9 -4 23 -4 L47 -7 48 -2 Q26 2 15 2 Q-15 5 -59 5Z';
  const leaf='M0 0Q5 -6 9 -5L11 -8 13 -7Q19 -12 23 -10L25 -13 27 -12 34 -15Q33 -9 29 -7L30 -6 26 -5Q23 -1 18 -1L16 1 11 0Q5 3 0 0Z';
</script>

{#snippet sections(id:string)}
  <defs>
    <clipPath id="{id}-tip"><rect x="-63" y="-29" width="21" height="58"/></clipPath>
    <clipPath id="{id}-whole"><rect x="-42" y="-29" width="105" height="58"/></clipPath>
    <clipPath id="{id}-upper"><rect x="-42" y="-29" width="105" height="29"/></clipPath>
    <clipPath id="{id}-lower"><rect x="-42" width="105" height="29"/></clipPath>
  </defs>
{/snippet}

<!-- One branching sprout silhouette throughout trimming, dipping, frying and serving. -->
{#snippet spear(coat=0,fry=0)}
  {@const shell=`hsl(${45-8*fry} ${42+38*fry}% ${91-22*fry}%)`}
  {@const ridge=`hsl(${42-12*fry} ${39+16*fry}% ${65-32*fry}%)`}
  <g stroke="#49643e" stroke-width="1.3">
    {#each leaves as l (l)}
      <g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({l[3]})">
        <path d={leaf} fill="#54844f"/>
        <path d="M1 -.2Q16 -3 32 -13m-13 9 2 -4m3 2 4 -3" fill="none" stroke="#9db477"/>
        {#if coat>0}<g opacity={coat}><path d={leaf} fill={shell} stroke={ridge}/><path d="M3 0l6 -3 5 .4 7 -5 5 -.8" stroke="#fff1bb" fill="none" stroke-width="2.2"/></g>{/if}
      </g>
    {/each}
    <path d={stalk} fill="#90ae6f"/>
    <path d="M-59 2Q-27 2 -4 .1L33 -2" fill="none" stroke="#cbd99b" stroke-width="2"/>
    <path d="M-2 -2Q8 -6 13 -14M6 2Q16 5 26 14M13 -2Q22 -7 31 -15M18 1Q29 4 41 6" fill="none" stroke="#748f55" stroke-width="4.8"/>
    {#if coat>0}<g opacity={coat}>
      <path d={stalk} fill={shell} stroke={ridge} stroke-width="2.8"/>
      <path d="M-2 -2Q8 -6 13 -14M6 2Q16 5 26 14M13 -2Q22 -7 31 -15M18 1Q29 4 41 6" fill="none" stroke={shell} stroke-width="5.6"/>
      <path d="M-40 1l4 1 4 -1m9 -.4 3 -1.3 4 .3m8 -.5 5 -1 3 .6" fill="none" stroke={ridge} stroke-width="1.4"/>
      <path d="m-36 -1 3 -.7m8 4 6 -.7m15 -3 5 -.8" fill="none" stroke="#fff6ca" stroke-width="2.4"/>
    </g>{/if}
    {#each crowns as c,j (c)}
      <g transform="translate({c[0]} {c[1]}) rotate({(j%3-1)*21}) scale({c[2]})">
        <path d="M-9 3Q-7 -1 -4 -2Q-6 -7 0 -7Q5 -9 7 -4Q12 -3 10 2Q9 7 3 7Q-1 10 -4 6Z" fill="#624a68" stroke="#47463f"/>
        {#each buds as b,k (b)}<ellipse cx={b[0]} cy={b[1]} rx="3.1" ry="2.7" fill={k%3===0?'#976a91':k%3===1?'#735479':'#835c86'} stroke="#62495e" stroke-width=".65"/>{/each}
        {#if coat>0}<g opacity={coat}>
          <path d="M-8 2l1 -3 2 -.7L-5 -5l2 -.4L-1 -8l2.8 .7 3 -.9 1.4 3.1 3.3 .5L10 -1l1 2.4L8 4.1l.5 2.2 -3.3 0L3 8 .1 7.3 -2 8l-1.6 -2.3 -2.8 .2Z" fill={shell} stroke={ridge} stroke-width="1.1"/>
          <path d="m-5.8 -.3 2 -1.3 2.4 .3M-.5 -4l2 -1.6 2 .3M1 4l1.4 -1.4 2 .1" fill="none" stroke="#fff4c4" stroke-width="2.4"/>
          <path d="m-4 3.2 1.2 -1L-.8 3m5 -4.5 .9 -.8 1.4 .7" fill="none" stroke={ridge}/>
          <path d="m-5 -3 1 -.6m8 6.5 1 -.7" stroke="#635649" stroke-width="1.2"/>
        </g>{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet piece(id:string,i:number,coat=0,fry=0)}
  <g transform="scale({i===0?.91:1} {i===0?.71:1}) translate(0 {i===1?4:i===2?-4:0})">
    <g clip-path="url(#{id}-{i===0?'whole':i===1?'upper':'lower'})">{@render spear(coat,fry)}</g>
    <path d={i===0?'M-41 -3.2l.2 8':i===1?'M-41 -3.2v3L3 -.5':'M-41 4.5V.5L4 0'} fill="none" stroke={coat?'#ddc18d':'#d5e0a9'} stroke-width="1.7"/>
  </g>
{/snippet}

{#snippet chilli(i:number)}
  <path d="m-2.8 -.8 2 -1.2 2.9 .7 .4 1.9 -2.1 .9 -3 -.8Z" fill={i%3?'#d64531':'#ed7750'} stroke="#973d2d" stroke-width=".62"/>
  {#if i%3===0}<ellipse cx=".5" cy="-.5" rx=".95" ry=".67" fill="#ffe6aa" stroke="none"/>{/if}
{/snippet}
{#snippet dip(level:number,dark:number,chopped:number,stir:number)}
  {@render dressing(level,dark,0,0)}
  {#each bits as b (b.i)}
    {#if chopped>(b.i+.3)/bits.length}
      {@const turn=stir*4*Math.PI}
      <g transform="translate({(10+44*stir)*(b.x*Math.cos(turn)-b.y*Math.sin(turn))-14*(1-stir)} {(3+7*stir)*(b.y*Math.cos(turn)+b.x*Math.sin(turn))}) rotate({b.angle+stir*78})">{@render chilli(b.i)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet mound(color:string)}
  <path d="M-32 2Q-29 -2 -22 -3L-15 -6Q-8 -8 -4 -11Q2 -13 8 -8Q12 -8 16 -5L24 -3Q30 -2 32 2Q28 8 0 9Q-25 9 -32 2Z" fill={color} stroke="#c8bea6" stroke-width=".85"/>
  <path d="m-21 1 7 -2 2 .5m4 -4 5 -2m14 7 6 1" fill="none" stroke="#d5cab3" stroke-width="1.2"/>
{/snippet}
{#snippet sesame()}
  <ellipse rx="2.25" ry="1.05" fill="#38363a" stroke="none"/><path d="m-.6 -.45 .9 -.1" stroke="#8c8787" stroke-width=".52"/>
{/snippet}
{#snippet batter(corn:number,flour:number,seed:number,mixed:number,water=0,wet=0,turn=0)}
  {@render bowl()}
  {#if water>0}<ellipse rx={63*Math.sqrt(water)} ry={13.5*Math.sqrt(water)} fill="#c6d9cd" stroke="#a8b8a9" stroke-width="1.2"/>{/if}
  {#if mixed<1}
    {#if corn>0}<g transform="translate(-18 -1) scale({.78*Math.sqrt(corn)})" opacity={1-mixed}>{@render mound('#faf8e9')}</g>{/if}
    {#if flour>0}<g transform="translate(16 0) scale({1.12*Math.sqrt(flour)})" opacity={1-mixed}>{@render mound('#ece0c5')}</g>{/if}
  {/if}
  {#if mixed>0}<g opacity={mixed*(1-wet)} transform="translate(0 -1) scale(1.71 1.05)">{@render mound('#f1e8d2')}</g>{/if}
  {#if wet>0}<g opacity={wet}><ellipse rx="63" ry="13.5" fill="#efe4c5" stroke="#d3c5a5" stroke-width="1"/><path d="M-51 -3q12 -6 26 -5m42 17q15 -.5 24 -4" stroke="#fff7de" stroke-width="1.8" fill="none"/></g>{/if}
  {#each seeds as s (s.i)}
    {#if seed>(s.i+.5)/seeds.length}
      <g transform="translate({(9+48*mixed)*(s.x*Math.cos(turn)-s.y*Math.sin(turn))+8*(1-mixed)} {(2.5+8*mixed)*(s.y*Math.cos(turn)+s.x*Math.sin(turn))-2}) rotate({s.angle+turn*27}) scale({1-.18*wet})">{@render sesame()}</g>
    {/if}
  {/each}
{/snippet}
