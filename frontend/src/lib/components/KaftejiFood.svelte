<svelte:options namespace="svg" />
<script module lang="ts">
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { chunk } from './ThaiPumpkinSoupFood.svelte';
  import { ring } from './KoshariFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { pepperBack, ingredient, dish, seasoning };
  export type Kind='potato'|'pepper'|'onion'|'pumpkin';
  export const kinds:Kind[]=['potato','pepper','onion','pumpkin'];
  const layout: [Kind, number, number, number][]=[
    ['potato',-38,-15,-9],['onion',-13,-19,8],['pumpkin',12,-18,-10],['potato',44,-13,4],
    ['pumpkin',-62,-8,12],['onion',-38,-5,-12],['potato',-10,-9,4],['pepper',23,-7,-9],['onion',66,-5,9],
    ['potato',-75,2,-14],['pepper',-45,4,8],['pumpkin',-14,4,-10],['onion',9,1,7],['potato',40,4,10],['pumpkin',67,5,-11],
    ['onion',-55,13,-8],['potato',-25,13,7],['onion',-4,17,5],['pumpkin',18,12,8],['potato',50,13,-9],['potato',18,21,-4]
  ];
  export const pieces=layout.map(([kind,x,y,a],i)=>({kind,x,y,a,i}));
  export const batches=kinds.map(k=>pieces.filter(v=>v.kind===k));
  const back='M-47 6 C-50 -4 -43 -21 -33 -23 Q-27 -29 -17 -24 Q-7 -31 5 -23 Q17 -27 29 -15 C39 -13 48 -5 47 5 Q46 16 31 16 Q18 24 2 20 Q-10 24 -22 18 Q-40 22 -47 6Z';
  const scorch=[[-34,-12,-32,1],[-18,-4,23,.9],[3,-14,5,1.15],[22,-3,-17,1],[32,7,-24,.66],[-4,12,3,.68]];
  const crust='M-89 2 C-91 -13 -50 -26 -12 -27 C23 -31 66 -21 82 -10 Q97 -1 85 10 Q68 27 20 29 Q-38 34 -76 17 Q-88 11 -89 2Z';
  export const grains=Array.from({length:36},(_,i)=>{const a=i*2.4000,r=Math.sqrt((i+.6)/36);return {i,x:77*r*Math.cos(a),y:22*r*Math.sin(a),pepper:i%2===1}});
</script>

{#snippet pepperBack(char:number,peeled=false,sheen=0)}
  <path d={back} fill={peeled?'#a1a654':`hsl(${104-34*char} ${34-8*char}% ${40-11*char}%)`} stroke={peeled?'#6e7840':'#44572d'}/>
  <path d="M-36 6q-4 -18 10 -23 M-15 12q-7 -14 5 -28 M5 11Q5 0 16 -11 M25 6l8 -6" stroke={peeled?'#ccca81':'#b4c883'} stroke-width={peeled?2:3.3} fill="none" opacity={peeled?.85:.86-.43*char}/>
  {#if !peeled && char>0}{#each scorch as b,i (b)}
    {@const s=ease(char,i*.06,.48+i*.09)}
    {#if s>0}<g transform="translate({b[0]} {b[1]}) rotate({b[2]}) scale({b[3]*s})">
      <path d="M-8 1Q-10 -2 -5 -5Q-1 -8 3 -5Q7 -6 9 -2Q10 1 5 3Q3 6 -1 4Q-7 6 -8 1Z" fill="#443d2b" stroke="#787246" stroke-width="1.7"/>
      <path d="M-5 -2q3 -4 7 -2" fill="none" stroke="#a29661" stroke-width="1.6"/>
    </g>{/if}
  {/each}{/if}
  {#if sheen>0}<path d="M-36 -6q2 -6 7 -8 M-19 6q-2 -8 1 -12 M14 -7l6 -4 M27 5l7 -4" stroke="#eadc8b" fill="none" stroke-width="2.4" opacity={.88*sheen}/>{/if}
{/snippet}

{#snippet ingredient(k:Kind,i:number,brown=0,spice=0)}
  {#if k==='potato'}
    {@render potatoCube()}
    {#if brown>0}<g opacity={brown} stroke-linejoin="round" stroke-width="1.15" stroke="#a06c32">
      <path d="M-12 -6 L0 -10 L12 -5 L11 7 L0 12 L-12 7Z" fill="#cc9144"/>
      <path d="M-12 -6L0 -10L12 -5L0 1Z" fill="#edba5a"/><path d="M0 1v10L-11 6l-.6 -10Z" fill="#dfa551" stroke="none"/>
      <path d="M-8 -5l5 -2 2 .3 M4 4l3 -1.5 M-8 3l2 1.2" stroke="#a86a31" stroke-width="1.45" fill="none"/><path d="m-5 -6 4 -1m-8 5 3 1" stroke="#f8d78a" fill="none"/>
    </g>{/if}
  {:else if k==='pumpkin'}<g transform="scale(1.13 {1.13-.08*brown})">{@render chunk(i,brown*.8)}</g>
  {:else if k==='onion'}{@render ring(i,0,.83*brown)}
    {#if spice>0}<g opacity={spice} fill="none" stroke="#91602d" stroke-width="1.5"><path d="M-12 -1l2 -2m8 -3 2 .4 m7 9 2 -.8 m-13 3 3 .3"/></g>{/if}
  {:else}<g transform="scale(.47 .39)">{@render pepperBack(0,true)}</g>{/if}
{/snippet}

{#snippet seasoning(salt:number,pepper:number)}
  {#each grains as g (g.i)}
    {#if (g.pepper?pepper:salt)>(g.i+.1)/36}<ellipse cx={g.x} cy={g.y} rx={g.pepper?1.12:1.45} ry=".86" fill={g.pepper?'#3f352b':'#fff9e8'} stroke={g.pepper?'#493925':'#ae975d'} stroke-width=".42"/>{/if}
  {/each}
{/snippet}

<!-- The same cross-section moves from the frying pan onto the board. -->
{#snippet dish(id:string,fill:number,set:number,salt=0,pepper=0)}
  {@const edge=mix(-101,101,fill)}
  <defs>
    <clipPath id="{id}-pool"><path d="M-110 -37 H{edge-5} Q{edge+5} -18 {edge} 0 T{edge+3} 40 H-110Z"/></clipPath>
  </defs>
  {#if fill>0}<g clip-path="url(#{id}-pool)">
    <path d={crust} transform="translate(0 {set*4})" fill="#d3a250" stroke="#a9803d" stroke-width="1.4"/>
    <path d={crust} fill={`hsl(${43+3*set} 88% ${60+13*set}%)`} stroke="#d5ab59" stroke-width="1.3"/>
    <path d="M-82 0q4 -10 26 -15m19 -5 13 -2 M28 23q29 -1 46 -11" stroke="#ffebac" stroke-width={2.2+set} fill="none"/>
    {#if set>0}<g opacity={set} fill="none" stroke="#d6ae5a" stroke-width="1.2"><path d="m-59 8 4 2m46 -23 5 -1m53 15 5 -1m-55 18 7 0m-25 -8 4 1"/></g>{/if}
  </g>{/if}
  {#each pieces as s (s.i)}
    {@const wet=ease(edge,s.x-13,s.x+12)}
    <g transform="translate({s.x} {s.y+wet*1.1}) rotate({s.a}) scale(.78 {mix(.79,.65,wet)})">{@render ingredient(s.kind,s.i,1,1)}</g>
  {/each}
  {#if salt>0 || pepper>0}{@render seasoning(salt,pepper)}{/if}
{/snippet}
