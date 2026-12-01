<svelte:options namespace="svg" />
<script module lang="ts">
  import SalmonFillet from './SalmonFillet.svelte';
  import { pakChoi } from './TofuStirFryFood.svelte';
  import { gingerDisc } from './NasiLemakFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { defs, half, slice, food, garnish, syrup };
  // Fillets first, then the four lengthwise halves. Coordinates denote the centre of each piece.
  export const pieces = [
    {x:116,y:113,a:-6,sx:101,sy:50,sa:4}, {x:152,y:136,a:4,sx:177,sy:50,sa:-4},
    {x:88,y:131,a:14,sx:81,sy:64,sa:5}, {x:153,y:101,a:0,sx:121,sy:63,sa:-5},
    {x:193,y:106,a:-12,sx:160,sy:64,sa:4}, {x:210,y:124,a:-31,sx:201,sy:64,sa:-8}
  ];
  export const cookedSlices = [[84,112],[110,142],[136,96],[170,118],[193,133],[69,125],[158,145],[127,125],[199,117],[107,100],[178,100],[172,140],[106,122],[145,111]];
  export type Topping = {kind:'chilli'|'ginger'|'herb'; on:number; dx:number; dy:number; a:number};
  export const toppings:Topping[] = [
    {kind:'chilli',on:0,dx:11,dy:0,a:-14}, {kind:'ginger',on:1,dx:9,dy:1,a:12},
    {kind:'ginger',on:0,dx:-16,dy:-1,a:-23}, {kind:'chilli',on:1,dx:-14,dy:-2,a:35},
    {kind:'herb',on:0,dx:-2,dy:-2,a:-21}, {kind:'herb',on:1,dx:0,dy:-5,a:17}, {kind:'herb',on:4,dx:0,dy:-2,a:-31}
  ];
</script>

{#snippet defs(id:string)}
  <defs>
    <g id="{id}-head">{@render pakChoi()}</g>
    {#each [-1,1] as side (side)}<clipPath id="{id}-half{side}"><rect x={side===1?0:-41} y="-60" width="41" height="84"/></clipPath>{/each}
  </defs>
{/snippet}

{#snippet half(id:string,side:number,face:number,wilt:number)}
  <g transform="scale({1-.095*wilt} {1-.23*wilt}) skewX({side*7*wilt})" clip-path="url(#{id}-half{side})">
    <use href="#{id}-head"/>
    <!-- The cut reveals the pale rib all the way to the root. The face is hidden against the pan. -->
    <path transform="scale({side} 1)" d="M0 -52 Q6 -40 3 -25 Q9 -31 14 -35 Q10 -23 5 -19 Q8 -15 5 -4 Q8 6 3.5 16 L0 18Z" fill="#eff0c8" stroke="#b6c598" stroke-width=".9" opacity={face}/>
    <path transform="scale({side} 1)" d="M1 -50 Q7 -45 6 -37 M11 -39 Q9 -27 4 -22 M21 -32 Q22 -24 14 -17" fill="none" stroke="#355935" stroke-width="2.4" opacity={wilt*.8}/>
  </g>
{/snippet}

{#snippet slice(ginger:boolean)}
  {#if ginger}<g transform="rotate(78) scale(.60 .57)">{@render gingerDisc()}</g>
  {:else}
    <path fill-rule="evenodd" d="M-7 .5 Q-8 -3 -3 -5 Q2 -7 6 -3 Q9 0 5 3.4 Q1 6 -4 4.7 Q-7 4 -7 .5Z M-3 .4 Q-3 2.4 .3 2 Q4 1.5 3.5 -.9 Q2.5 -3 0 -2.2 Q-3 -1.6 -3 .4Z" fill="#e35239" stroke="#973c2c" stroke-width="1"/>
    <path d="M-4.9 -1.4 q2 -3.1 5 -3" fill="none" stroke="#ff9e67" stroke-width="1"/><ellipse cx="2.8" cy="1.7" rx="1.2" ry=".8" fill="#fbe3a5" stroke="none"/>
  {/if}
{/snippet}

{#snippet food(id:string,i:number,cook:number,face=0)}
  {#if i<2}
    <g transform="translate(0 5) scale(1.02 .86)">
      <!-- The thin silvery skin stays underneath, including when the flesh turns opaque. -->
      <path d="M-34 -3 Q-19 4 5 3 Q25 4 33 0 L32 4 Q11 11 -17 7 Q-34 5 -34 0Z" fill="#667474" stroke="#465350" stroke-width="1.8"/>
      {#if cook<1}<SalmonFillet/>{/if}
      {#if cook>0}<g opacity={cook}><SalmonFillet cooked/></g>{/if}
      <path d="M-31 -.2q7 3.5 15 3.9m13 1.7q15 1 27 -1.5" fill="none" stroke="#9b5327" stroke-width={1+1.6*cook} opacity={.35+.58*cook}/>
      <path d="M-17 -12q3 2 7 1m13 4q6 2 10 1.4" fill="none" stroke="#fff0c4" stroke-width="1.4" opacity={.65*cook}/>
    </g>
  {:else}
    {@const s=i%2?1:-1}
    <g transform="scale(.54 .39) rotate(-83) translate({-s*13} 17)">{@render half(id,s,face,cook)}</g>
  {/if}
{/snippet}

{#snippet garnish(g:Topping)}
  {#if g.kind==='herb'}<g transform="rotate({g.a}) scale(.39)">{@render sprig()}</g>
  {:else}<g transform="rotate({g.a}) scale(.76)">{@render slice(g.kind==='ginger')}</g>{/if}
{/snippet}

{#snippet syrup(amber:number,thin:number,swirl=0,amount=1)}
  {#if amount>0}
    <g transform="translate({146+5*swirl} 120) scale({Math.sqrt(amount)*(1+.045*thin)} {Math.sqrt(amount)*(1+.09*thin)})">
      <ellipse rx="88" ry="26" fill={'hsl('+mix(46,23,amber)+' '+mix(63,79,amber)+'% '+(mix(71,29,amber)+thin*10)+'%)'} stroke={'hsl('+mix(45,23,amber)+' 61% '+mix(57,23,amber)+'%)'} stroke-width="1.3"/>
      <g fill="none" stroke={amber>.6?'#e4a654':'#fff1c0'} opacity=".8">
        <path d="M-77 -5q12 -10 36 -12 m79 37q21 -3 31 -9" stroke-width={2.2-1.1*thin}/>
        <path d="M-31 20q11 2 22 2 m42 -41q13 1 19 4" stroke-width={1.6-.6*thin}/>
      </g>
    </g>
  {/if}
{/snippet}
