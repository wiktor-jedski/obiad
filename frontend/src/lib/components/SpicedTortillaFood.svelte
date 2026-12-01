<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { onion, chopped } from './ChickenCouscousFood.svelte';
  import { cherry } from './ChickenLiverWithChickpeasFood.svelte';
  import { round } from './ChickenGratinFood.svelte';
  import { eggs } from './FavaFood.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { sites } from './MejadraKitchen.svelte';
  export { ingredient, transfer, tortilla, contents, mixingBowl };
  type Food='onion'|'chilli'|'potato'|'cherry'|'stalk'|'leaf';
  type Piece={kind:Food; i:number; x:number; y:number; a:number};
  function scatter(kind:Food,n:number,rx:number,ry:number,phase:number):Piece[]{
    return Array.from({length:n},(_,i)=>{const a=i*2.39996+phase,r=Math.sqrt((i+.5)/n);return {kind,i,x:rx*r*Math.cos(a),y:ry*r*Math.sin(a),a:(i*31)%61-30};});
  }
  function placed(kind:Food,spots:number[][]):Piece[]{return spots.map(([x,y,a],i)=>({kind,i,x,y,a}));}
  export const aromatics=[...scatter('onion',14,75,20,.75),...placed('chilli',[[-35,-6,-12],[24,-14,10],[45,10,-16],[-16,15,12]])];
  export const potatoes=placed('potato',[[-62,-5,-22],[-31,-14,7],[1,-10,-14],[39,-12,6],[62,-3,19],[-52,10,12],[-18,9,-14],[17,14,9],[48,8,-9],[12,-1,-10]]);
  export const tomatoes=placed('cherry',[[-47,-11,-6],[-8,-17,0],[22,-12,3],[56,-5,9],[-65,3,7],[-31,5,0],[1,8,2],[36,9,-11]]);
  export const stalks=scatter('stalk',23,78,22,1.8);
  export const garnish=[...scatter('leaf',19,77,21,2.1),...placed('chilli',[[-42,-2,-18],[11,-13,13],[53,3,16],[-4,15,-9]])];
  const all=[...aromatics,...potatoes,...tomatoes,...stalks];
  const foam=sites(28);
  const yolks=[[-43,-3],[-24,-5.7],[-4,-6],[17,-6],[38,-3],[-32,4],[0,4.2],[27,4.2]];
</script>

{#snippet ingredient(s:Piece, soft=0, spice=0)}
  {#if s.kind==='onion'}{@render onion(soft,.58*soft,0)}
    {#if spice>0}<g opacity={spice*.82}>{@render onion(1,1,.65)}</g>{/if}
  {:else if s.kind==='chilli'}
    <path d="M-15 -2.7 Q-5 1 1 .8 Q7 .9 15 -2.8 Q10 2.8 2 3.1 Q-6 4 -15 -.6Z" fill={soft?'#bc4736':'#dc503b'} stroke="#963a2d" stroke-width=".95"/>
    <path d="M-12 -1.5 Q-2 2.5 6 1" fill="none" stroke="#f18a60" stroke-width=".85"/>
  {:else if s.kind==='potato'}<g transform="scale(.94 .87)">{@render round()}</g>
  {:else if s.kind==='cherry'}<g transform="scale(.66 .66)">{@render cherry()}</g>
  {:else if s.kind==='stalk'}
    <path d="M-2.85 -1.25 Q-1 -1.7 2.7 -.65 L2.1 1.65 Q0 1.1 -3 .85Z" fill="#93ae5c" stroke="#57753d" stroke-width=".8"/>
  {:else}<g transform="scale(1.3)">{@render chopped()}</g>{/if}
{/snippet}

<!-- The food starts inside the actual tipped dish, crosses its lip, and ends at
     its permanent position on the skillet. Coordinates here are skillet-local. -->
{#snippet transfer(list:Piece[], t:number, lipX:number, lipY:number)}
  {@const dir=lipX<0?1:-1}
  {@const tip=ease(t,.06,.24)-ease(t,.78,.91)}
  {@const exit=ease(t,.79,.98)}
  {@const theta=dir*tip*.62}
  {@const lx=lipX-dir*exit*64}
  {@const ly=lipY-exit*56}
  {#if exit<1}
    <g transform="translate({lx} {ly}) rotate({theta*180/Math.PI}) scale(.51 .43) translate({-dir*71} 0)" opacity={1-exit}>{@render bowl()}</g>
  {/if}
  {#each list as s,j (s)}
    {@const release=.21+.44*j/Math.max(1,list.length-1)}
    {@const slide=ease(t,release-.115,release)}
    {@const drop=part(t,release,release+.142)}
    {@const bx=((s.x*.56-dir*71)*.51)*(1-slide)}
    {@const by=((s.y*.38-2)*.43)*(1-slide)}
    {@const x=lx+bx*Math.cos(theta)-by*Math.sin(theta)}
    {@const y=ly+bx*Math.sin(theta)+by*Math.cos(theta)}
    <g transform="translate({mix(x,s.x,drop)} {mix(y,s.y,drop*drop)}) rotate({s.a+(1-drop)*theta*57.3}) scale({mix(.65,1,drop)})">{@render ingredient(s)}</g>
  {/each}
{/snippet}

{#snippet contents(list:Piece[],soft=1,spice=1,stir=0)}
  {#each list as s (s)}
    {@const a=stir+.16*Math.sin(stir)*Math.sin(s.i*2.5)}
    {@const x=s.x*Math.cos(a)-s.y*3.4*Math.sin(a)}
    {@const y=s.x*Math.sin(a)/3.4+s.y*Math.cos(a)}
    <g transform="translate({x} {y}) rotate({s.a+16*Math.sin(a)})">{@render ingredient(s,soft,spice)}</g>
  {/each}
{/snippet}

{#snippet tortilla(id:string,fill:number,set:number,brown:number,topped=false)}
  {@const edge=mix(-94,96,fill)}
  <defs>
    <clipPath id="{id}-pool"><path d="M-100 -40 H{edge-5} Q{edge+5} -13 {edge} 0 Q{edge-5} 13 {edge+4} 40 H-100Z"/></clipPath>
  </defs>
  {#if fill>0}<g clip-path="url(#{id}-pool)">{@render eggs(1,set,brown)}</g>{/if}
  {#each all as s,j (s)}
    {@const wet=ease(edge,s.x-15,s.x+16)}
    {@const waterline=s.kind==='cherry'?2.4:s.kind==='potato'?1.5:1.9}
    {@const faded=s.kind==='onion'?.56:s.kind==='stalk'?.22:.06}
    <clipPath id="{id}-top{j}"><rect x="-28" y="-21" width="56" height={mix(44,21+waterline,wet)}/></clipPath>
    <g transform="translate({s.x} {s.y+wet*2})" opacity={1-faded*wet}>
      <g clip-path="url(#{id}-top{j})"><g transform="rotate({s.a})">{@render ingredient(s,1,1)}</g></g>
    </g>
  {/each}
  {#if fill===1 && set>0}
    <path d="M-85 4 Q-65 27 -3 26 Q56 29 85 8" stroke="#f1cc75" stroke-width={1+set*2.5} fill="none" opacity={set}/>
    {#if set<1}<g transform="scale({1-set*.77} {1-set*.75})" opacity={.8*(1-set)} stroke="#ffe49a" stroke-width="1.6" fill="none"><path d="M-30 -2 Q-19 -5 -11 -3 M-9 7 Q4 9 10 5 M15 -6 l14 -2"/></g>{/if}
  {/if}
  {#if topped}{@render contents(garnish,0,0)}{/if}
{/snippet}

{#snippet mixingBowl(beaten:number,season:number,level=1,turn=0)}
  {@render bowl()}
  {#if level>0}
    <g transform="translate({53*(1-level)} 0) scale({Math.sqrt(level)} {level})">
      <ellipse rx="63" ry="13" fill="hsl({46-4*beaten} {41+47*beaten}% {84-20*beaten}%)" stroke="#b69b6b" stroke-width="1.2"/>
      {#each yolks as [x,y],i (x)}
        {@const broken=ease(beaten,.039*i,.66+.048*i)}
        {#if broken<1}<g transform="translate({x+broken*4*Math.sin(turn*22+i)} {y}) scale({1+1.3*broken} {1-broken})">{@render yolk(0,0,.94)}</g>{/if}
      {/each}
      {#each foam as q (q.i)}
        <ellipse cx={q.x*54} cy={q.y*10} rx={1.2+q.i%3*.45} ry=".8" fill="#ffecb6" stroke="#cca551" stroke-width=".5" opacity={beaten}/>
        <circle cx={mix(q.x>0?24:-24,q.x*51,beaten)+5*q.y} cy={q.y*8} r={q.i%2?1:.8} fill={q.i%2?'#655242':'#fffbdd'} stroke="none" opacity={season}/>
      {/each}
      {#if turn>0 && turn<1}<path d="M-42 -.2 C-28 -8 12 -9 26 -4 C41 2 11 7 -14 5 Q-32 4 -13 .8" transform="translate({4*Math.sin(turn*24)} 0)" fill="none" stroke="#fff0b4" stroke-width="2" opacity={Math.sin(Math.PI*turn)}/>{/if}
    </g>
  {/if}
{/snippet}
