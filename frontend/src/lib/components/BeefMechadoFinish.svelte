<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { bay, stream } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { mound } from './SushiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { braise, seasonings, potatoes, potatoRound, beef, roots, leaves, sizeOf, beefY, vapour, ripple, sauceColor } from './BeefMechadoFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const size=(move:number)=>1-.23*move;
  const potX=(move:number)=>160-75*move+size(move)*146*move;
  const potY=(move:number)=>124-31*size(move)-14*Math.sin(Math.PI*move);
  const portions=[{beef:4,root:0,bx:227,by:143,px:216,py:152},{beef:7,root:6,bx:249,by:151,px:255,py:139}];
  const gravy=sauceColor(1,1);
</script>

{#snippet meal(withLeaves:boolean,meat1=-1,meat2=-1,root1=-1,root2=-1)}
  {@render braise(1,.51,1,1,0,meat1,meat2)}{@render potatoes(1,1,root1,root2)}{@render seasonings(1,0,1,withLeaves)}
{/snippet}

{#snippet discardBowl()}
  <g transform="translate(48 126) scale(.53 .64)">{@render bowl()}
    <path d="M-34 -2q10 -6 15 0t15 0m-9 5q8 -5 16 -1t11 -2" fill="none" stroke="#ad7a4d" stroke-width="3.4"/>
  </g>
{/snippet}

{#if step===16}
  {@const move=ease(p,.08,.51)}
  {@const rest=part(p,.5,.95)}
  {@const heat=.41*(1-ease(p,.06,.24))}
  {@const reveal=ease(move,.36,.68)}
  <g transform="translate(14 4)">
    {#if reveal<1}<g transform={panToCounter(move)}>{@render burner(146,177,heat)}</g>{/if}
    {#if reveal>0}<g opacity={reveal}>{@render counterBase(move,heat)}</g>{/if}
  </g>
  <g transform="translate({potX(move)} {potY(move)}) scale({size(move)}) translate(-160 -93)">
    {@render meal(true)}{@render ripple(p,.51,.76*(1-ease(p,.14,.67)))}{@render vapour(p,.9-.4*rest)}
  </g>
  {#if move>.8}<g opacity={ease(move,.8,1)}>{@render timer('3 min',rest)}</g>{/if}
{:else if step===17}
  {@const cx=potX(1)}
  {@const cy=potY(1)}
  {@const s=size(1)}
  {@const t=2*part(p,.22,.89)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const phase=t-k}
  {@const dishX=48}
  {@const dishY=126}
  <g transform="translate(14 4)">{@render counterBase(1,0)}</g>
  <g transform="translate({cx} {cy}) scale({s}) translate(-160 -93)">{@render meal(false)}{@render vapour(p,.53)}</g>
  <g opacity={ease(p,.025,.19)}>{@render discardBowl()}</g>
  {#each leaves as xy,i (xy)}
    {@const f=t-i}
    {@const carry=ease(f,.24,.68)}
    {@const fall=ease(f,.68,.85)}
    {@const x=mix(cx+s*(xy[0]-160),dishX-6+12*i,carry)}
    {@const y=mix(cy+s*(xy[1]-93),dishY-28,carry)-32*Math.sin(Math.PI*carry)+26*fall}
    <g transform="translate({x} {y}) rotate({xy[2]+28*carry+18*fall}) scale({.86*s})">{@render bay()}</g>
  {/each}
  {#if p>=.21 && p<.91}
    {@const leaf=leaves[k]}
    {@const take=ease(phase,.045,.20)}
    {@const carry=ease(phase,.24,.68)}
    {@const release=ease(phase,.68,.8)}
    {@const back=ease(phase,.80,1)}
    {@const startX=cx+s*(leaf[0]-160)}
    {@const startY=cy+s*(leaf[1]-93)}
    {@const next=leaves[Math.min(1,k+1)]}
    {@const x=mix(mix(startX,dishX-6+12*k,carry),cx+s*(next[0]-160),back)}
    {@const y=mix(mix(startY,dishY-28,carry)-32*Math.sin(Math.PI*carry)-20*(1-take),cy+s*(next[1]-93)-20,back)-13*Math.sin(Math.PI*back)}
    <g transform="translate({x} {y}) rotate({-12+23*carry}) scale(.73)" opacity={ease(p,.21,.23)-ease(p,.87,.91)}>{@render tongs(1-take+release)}</g>
  {/if}
{:else if step===18}
  {@const clear=ease(p,.005,.075)}
  {@const frame=ease(p,.05,.19)}
  {@const cx=mix(potX(1),75,frame)}
  {@const cy=mix(potY(1),103,frame)}
  {@const s=mix(size(1),.47,frame)}
  {@const t=2*part(p,.19,.95)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const phase=t-k}
  {@const movedA=t>=.2}
  {@const movedB=t>=1.2}
  {@const dipped=ease(phase,.025,.2)}
  {@const full=ease(phase,.2,.3)}
  {@const carry=ease(phase,.30,.62)}
  {@const tip=ease(phase,.62,.82)}
  {@const retract=ease(phase,.82,1)}
  {@const serving=portions[k]}
  {@const startX=cx+s*(beef[serving.beef][0]-160)}
  {@const startY=cy+s*(beefY(serving.beef,.51)-93)}
  {@const next=portions[Math.min(k+1,1)]}
  {@const lx=mix(mix(startX,serving.bx-4,carry),cx+s*(beef[next.beef][0]-160),retract)}
  {@const ly=mix(mix(startY-21*(1-dipped),serving.by-34,carry)-29*Math.sin(Math.PI*carry),cy+s*(beefY(next.beef,.51)-93)-21,retract)-13*Math.sin(Math.PI*retract)}
  {@const amount=(ease(t,.65,.82)+ease(t,1.65,1.82))/2}
  {#if clear<1}
    <g opacity={1-clear}>
      <g transform="translate(14 4)">{@render counterBase(1,0)}</g>
      {@render discardBowl()}
      {#each leaves as xy,i (xy)}<g transform="translate({42+12*i} 124) rotate({xy[2]+46}) scale({.86*size(1)})">{@render bay()}</g>{/each}
    </g>
  {/if}
  <g transform="translate({cx} {cy}) scale({s}) translate(-160 -93)">
    {@render meal(false,movedA?portions[0].beef:-1,movedB?portions[1].beef:-1,movedA?portions[0].root:-1,movedB?portions[1].root:-1)}{@render vapour(p,.65)}
  </g>
  <g opacity={ease(frame,.42,1)}>
    <g transform="translate(225 147) scale(1.29 1.33)">{@render plate()}</g>
    {#if amount>0}
      <g transform="translate({mix(228,237,amount)} 147) scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
        <path d="M-37 0Q-39 -8 -21 -12Q-12 -15 -3 -12Q13 -16 25 -11Q42 -7 40 0Q43 8 25 12Q11 15 -7 12Q-23 13 -34 7Z" fill={gravy} stroke="#713c2c" stroke-width="1.3"/>
        <path d="M-29 3q7 6 16 5m27 2q8 0 11 -3" fill="none" stroke="#d78752" stroke-width="1.6"/>
      </g>
    {/if}
    {@render mound(191,142,24,12.5)}
    <g transform="translate(192 129) scale(.7)">{@render steam(p,.65)}</g>
  </g>
  {#if p>.16 && p<.955}
    <g opacity={ease(p,.16,.195)-ease(p,.92,.955)}>
      {@render stream(lx+8,ly+5,serving.bx,serving.by+2,gravy,6,Math.sin(tip*Math.PI))}
      <g transform="translate({lx} {ly}) rotate({52*tip*(1-retract)}) scale(.87) translate(11 1)"><KitchenLadle full={full*(1-tip)} liquid={gravy}/></g>
    </g>
  {/if}
  {#each portions as piece,i (piece)}
    {#if t>=i+.2}
      {@const age=t-i}
      {@const load=ease(age,.2,.3)}
      {@const fall=ease(age,.64,.82)}
      {#each [false,true] as isRoot (isRoot)}
        {@const source=isRoot?roots[piece.root]:beef[piece.beef]}
        {@const dx=isRoot?piece.px:piece.bx}
        {@const dy=isRoot?piece.py:piece.by}
        {@const x=fall===1?dx:mix(mix(cx+s*(source[0]-160),lx+(isRoot?5:-4),load),dx,fall)}
        {@const y=fall===1?dy:mix(mix(cy+s*((isRoot?source[1]+3:beefY(piece.beef,.51))-93),ly-(isRoot?1:3),load),dy,fall*fall)}
        {@const startSize=isRoot?.63+(piece.root%3)*.045:sizeOf(piece.beef)}
        <g transform="translate({x} {y}) rotate({isRoot?-17:8*i-3}) scale({mix(mix(s*startSize,.49,load),isRoot?.75:.96,fall)})">
          {#if isRoot}{@render potatoRound(1)}{:else}{@render cube(1,.30)}<path d="M-12 0q8 1 11 4l5 -1 9 -5 -1 8 -10 6 -13 -3Z" fill={gravy} opacity=".55" stroke="none"/>{/if}
        </g>
      {/each}
    {/if}
  {/each}
  {#if amount>0}<g transform="translate(232 126) scale(.9)">{@render steam(p,amount*.9)}</g>{/if}
{/if}
