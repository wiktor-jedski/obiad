<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { foundations, joint } from './ChickenBasquaiseFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const joints=[{x:82,y:110,a:-14,rawX:212,rawY:39,px:221,py:138},{x:144,y:104,a:12,rawX:251,rawY:39,px:261,py:141},{x:85,y:107,a:12,rawX:215,rawY:54,px:224,py:152},{x:144,y:107,a:-6,rawX:254,rawY:53,px:265,py:155}];
  const grains=Array.from({length:18},(_,i)=>({i,dx:Math.sin(i*2.39)*(2+(i%6)),dy:(i%4)-2}));
</script>

{#snippet heating()}
  {@const melt=ease(p,.34,.91)}
  {@const down=ease(p,.03,.24)}
  {@const fall=ease(p,.22,.35)}
  {@const pour=part(p,.40,.91)*.32}
  {@render burner(160,177,.15+.68*ease(p,.02,.22))}
  {@render foundations(.58*melt+.42*ease(p,.50,.76))}
  {#if p<.48}<g transform="translate({113+25*down-58*ease(p,.33,.48)} {56+4*down-29*ease(p,.33,.48)}) rotate({-41*ease(p,.18,.34)}) scale(.92)" opacity={1-ease(p,.37,.48)}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({mix(113+25*down,143,fall)} {mix(53+4*down,95,fall*fall)}) scale({1-melt} {(1-melt)*(1-.4*melt)})">{@render butter()}</g>{/if}
  {#if p>.40 && pour<.3}<g transform="translate(159 93) scale(.75) translate(-159 -120)" opacity={ease(p,.40,.42)}>{@render oilBottle(pour)}</g>{/if}
  {#if melt>.15}<g opacity={melt*.72} fill="#fbe3a0" stroke="none">{#each grains as g (g.i)}<ellipse cx={145+Math.cos(g.i*2.4)*(8+g.i*2)} cy={95+Math.sin(g.i*2.4)*(2+g.i*.46)} rx={1.5+g.i%3} ry="1.05"/>{/each}</g>{/if}
{/snippet}

{#snippet seasoning(x:number,y:number,pepper:boolean,f:number)}
  {#if f>0 && f<1}<g transform="translate(0 {y-105})" opacity={ease(f,0,.1)-ease(f,.81,1)}>{@render shaker(x,pepper,f)}</g>{/if}
  {#each grains as g (g.i)}
    {@const d=part(f,.03+g.i*.027,.27+g.i*.027)}
    {#if d>0 && d<1}<ellipse cx={x+g.dx*.75} cy={mix(y-43,y+g.dy,d*d)} rx={pepper?.95:1.3} ry=".9" fill={pepper?'#423329':'#fbf2da'} stroke="none"/>{/if}
  {/each}
{/snippet}

{#snippet batches()}
  {@const t=step===6?part(p,.01,.98):1}
  {@const transfer=step===7?part(p,.025,.94):0}
  {@const retire=ease(t,.66,.77)}
  {#if retire<1}<g transform="translate(233 46) scale(.75 .91)" opacity={1-retire}>{@render plate()}</g>{/if}
  <g transform="translate(112 106) scale(.77) translate(-160 -93)">{@render burner(160,177,.90)}{@render foundations(1,ease(t,.20,.82))}</g>
  <g transform="translate(246 149) scale(.76 .96)">{@render plate()}<g transform="scale(1.16 .85)">{@render towel(ease(t,.39,.52)+.1*transfer)}</g></g>
  {#each joints as j,i (j)}
    {@const b=Math.floor(i/2)}
    {@const n=i%2}
    {@const f=b?part(t,.54,1):part(t,0,.54)}
    {@const load=part(f,n*.105,(n+1)*.105)}
    {@const arrive=ease(load,.12,.84)}
    {@const turn=part(f,.39+n*.14,.53+n*.14)}
    {@const flip=ease(turn,.16,.82)}
    {@const taking=b===0?part(f,.67+n*.165,.835+n*.165):part(transfer,n*.5,(n+1)*.5)}
    {@const move=ease(taking,.13,.85)}
    {@const brown=.14*ease(f,.24,.39)+.86*ease(flip,.39,.61)}
    {@const x=mix(mix(j.rawX,j.x,arrive),j.px,move)}
    {@const y=mix(mix(j.rawY,j.y,arrive)-8*Math.sin(arrive*Math.PI),j.py,move)-10*Math.sin(flip*Math.PI)-39*Math.sin(move*Math.PI)}
    {@const grip=Math.max(ease(load,0,.14)-ease(load,.84,1),ease(turn,0,.16)-ease(turn,.82,1),ease(taking,0,.13)-ease(taking,.85,1))}
      <g transform="translate({x} {y}) rotate({j.a+9*Math.sin(move*Math.PI)}) scale(.79 {.79*(1-.82*Math.sin(Math.PI*flip))})">{@render joint(id,i,brown,flip,0)}
        <g opacity={ease(f,.24,.31)} fill="#fff1cd" stroke="none"><ellipse cx="-7" cy="-4" rx="1.35" ry=".8"/><ellipse cx="-12" cy="3" rx="1.1" ry=".85"/><circle cx="5" cy="-3" r=".95"/></g><path d="m-4 3 1 .3 m7 -.7 1 -.2 m-12 -9 1 .5" stroke="#493728" stroke-width="1.6" opacity={ease(f,.30,.40)}/>
      </g>
      {#if grip>0}
        <g transform="translate({x+3} {y-7*(1-grip)}) rotate(20) scale(.68)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
      {/if}
  {/each}
  {#if step===6}
    {#each [0,1] as b (b)}
      {@const f=b?part(t,.54,1):part(t,0,.54)}
      {#each [0,1] as n (n)}
        {@const sh=part(f,.21+n*.09,.30+n*.09)}
        {@render seasoning(82+61*sh,106,n===1,sh)}
      {/each}
    {/each}
  {/if}
  {#if step===7 && transfer<.95}<g opacity={.5*(1-transfer)}>{@render steam(111,88,p)}</g>{/if}
{/snippet}
{#if step===5}{@render heating()}{:else}{@render batches()}{/if}
