<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import FalafelPrep from './FalafelPitaPrep.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { tomato } from './FalafelPitaFood.svelte';
  import { pepperFlesh } from './PaprikaCreamPorkStewFood.svelte';
  import { definitions, cut, cuts, center, pieces, grain, wedge, vegetable } from './VenezuelanShreddedBeefFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sides=[-1,1];
  const vegRows=[{k:0,x:100,y:91},{k:1,x:100,y:141},{k:2,x:216,y:76},{k:2,x:216,y:116},{k:2,x:216,y:156}];
  const pass=[-16,-8,0,8,16];
  const grains=Array.from({length:18},(_,i)=>({i,dx:(i*17%31)-15,dy:(i*11%21)-10}));
  const blade=(x:number,y:number,a=-103,scale=.65)=>`translate(${x} ${y}) rotate(${a}) scale(${scale}) translate(48 22)`;
  const steakX=147;
  const offset=(i:number,t:number)=>i*8*ease(t,3-i+.69,3-i+.93);
  const strokeTop=[67,116,62];
  function vegStroke(k:number,t:number){
    const n=Math.min(4,Math.floor(t)), f=t-n, reset=ease(f,.77,1);
    const y0=strokeTop[k], y1=k===0?111:k===1?159:176;
    return {x:(k===2?216:100)+mix(pass[n],pass[Math.min(4,n+1)],reset),y:mix(y0,y1,part(f,.10,.69))-((y1-y0)+9*Math.sin(Math.PI*reset))*reset};
  }
</script>

{#snippet skirt()}
  {@const t=3*part(p,.035,.92)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const b=3-n}
  {@const back=ease(f,.76,1)}
  {@render board()}
  <g transform="translate({steakX} 124) scale(1.05 1.15)">{#each pieces as i (i)}<g transform="translate({center(i)+offset(i,t)} 0)">{@render cut(id,i,false,i===0?0:ease(t,3-i+.69,3-i+.93))}</g>{/each}</g>
  {#if p<.99}<g opacity={1-ease(p,.92,.99)}><ChefKnife transform={blade(steakX+1.05*mix(cuts[b],cuts[Math.max(1,b-1)],back),mix(92,148,part(f,.10,.69))-54*back-15*Math.sin(Math.PI*back))}/></g>{/if}
{/snippet}
{#snippet season()}
  {@const flip=4*part(p,.39,.61)}
  {@render board()}
  {#each pieces as i (i)}
    {@const s=ease(flip-i,.15,.78)}
    {@const outer=part(p,0,.39)}
    {@const inner=part(p,.61,.985)}
    {@const x=steakX+1.05*(center(i)+offset(i,3))}
    {@const y=124-21*Math.sin(Math.PI*s)}
    <g transform="translate({x} {y}) scale(1.05 {1.15*Math.cos(s*Math.PI)})">
      {@render cut(id,i,false)}
      {#each grains as g (g.i)}
        {@const type=g.i%3}
        {@const hit=(type+(i+.36+g.i*.018)/4)/3}
        {#if (s<.5?outer:inner)>=hit}<g transform="translate({g.dx} {g.dy})">{@render grain(g.i)}</g>{/if}
      {/each}
    </g>
  {/each}
  {#if p>=.39 && p<=.61}
    {@const i=Math.min(3,Math.floor(flip))}
    {@const f=flip-i}
    {@const tip=ease(f,.15,.78)}
    {@const back=ease(f,.82,1)}
    <g transform="translate({steakX+1.05*mix(center(i)+offset(i,3),center(Math.min(3,i+1))+offset(Math.min(3,i+1),3),back)} {123-21*Math.sin(Math.PI*tip)-17*(1-ease(f,0,.15))-12*back}) rotate({-27+24*Math.sin(Math.PI*tip)}) scale(.72)" opacity={ease(p,.39,.401)-ease(p,.596,.61)}>{@render tongs(1-ease(f,.07,.17)+ease(f,.77,.94))}</g>
  {:else}
    {@const t=3*(p<.39?part(p,0,.39):part(p,.61,.985))}
    {@const k=Math.min(2,Math.floor(t))}
    {@const f=t-k}
    {@const x=steakX+mix(center(0)+offset(0,3)-19,center(3)+offset(3,3)+19,f)*1.05}
    <g opacity={ease(f,0,.07)-ease(f,.95,1)}>{#if k===0}<g transform="translate({x} 78) rotate({35+5*Math.sin(f*19)}) scale(.70)">{@render spoon()}{#each [0,3,6,9,12] as j (j)}<g transform="translate({j-7} {-3+j%3})">{@render grain(j)}</g>{/each}</g>
    {:else}<g transform="translate({x} 16) scale(.91)">{@render shaker(0,k===2,f)}</g>{/if}</g>
    {#each pieces as i (i)}{#each grains as g (g.i)}{#if g.i%3===k}
      {@const hit=(i+.36+g.i*.018)/4}
      {@const fall=part(f,hit-.12,hit)}
      {#if fall>0 && fall<1}<g transform="translate({mix(x,steakX+1.05*(center(i)+offset(i,3)+g.dx),fall)} {mix(77,124+1.15*(p<.39?g.dy:-g.dy),fall*fall)})">{@render grain(g.i)}</g>{/if}
    {/if}{/each}{/each}
  {/if}
{/snippet}
{#snippet quarters()}
  {@const t=3*part(p,.03,.94)}
  {@const open=ease(t,.66,.97)}
  {@render board()}
  <defs>
    {#each sides as s (s)}<clipPath id="{id}-half{s}"><rect x={s<0?-49:0} y="-49" width="49" height="99"/></clipPath>{/each}
    <g id="{id}-bulb" transform="translate(-148 -115)">{@render peeledOnion()}</g>
    <g id="{id}-half"><path d="M-30 9C-30 -7 -12 -24 0 -25Q27 -19 30 9Q4 23 -30 9Z" fill="#ecdfb0" stroke="#b79f70"/><path d="M-23 8Q-21 -10 -3 -20M-11 11Q-9 -6 0 -18M2 12Q8 -1 4 -15M18 10Q19 -4 13 -10" stroke="#c6b388" stroke-width="1.7" fill="none"/></g>
  </defs>
  {#each sides as s,i (s)}
    {@const cx=155+49*s*open}
    {@const cy=121+(i?6:-4)*open}
    {#if open<1}<g transform="translate({155+s*16*open} {cy}) rotate({s*13*open})" opacity={1-open}><use href="#{id}-bulb" clip-path="url(#{id}-half{s})"/></g>{/if}
    {#if open>0}{#each sides as q (q)}
      {@const split=ease(t,1+i+.66,1+i+.93)}
      <g transform="translate({cx+q*12*split} {cy+q*3*split})" opacity={open}>
        {#if split<1}<use href="#{id}-half" clip-path="url(#{id}-half{q})" opacity={1-split}/>{/if}
        {#if split>0}<g transform="translate({q*13} 0) scale({q} 1.13)" opacity={split}>{@render wedge()}</g>{/if}
      </g>
    {/each}{/if}
  {/each}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const x=n===0?155:n===1?106:204}
  {@const y=n===0?121:n===1?117:127}
  <g opacity={ease(f,0,.09)-ease(f,.78,1)}><ChefKnife transform={blade(x,y-(n===0?42:28)+(n===0?81:48)*part(f,.09,.66),-104,.55)}/></g>
{/snippet}
{#snippet sliceVeg()}
  {@const t=part(p,.03,.96)*3}
  {@const k=Math.min(2,Math.floor(t))}
  {@const a=vegStroke(k,5*part(t-k))}
  <g transform="translate(0 -38) scale(1 1.30)">{@render board()}</g>
  {#each vegRows as r,j (r)}
    {@const time=5*part(t-r.k)}
    {@const y0=strokeTop[r.k]}
    {@const y1=r.k===0?111:r.k===1?159:176}
    {@const hit=.10+.59*(r.y+(r.k===0?18:r.k===1?14:15)-y0)/(y1-y0)}
    {@const done=Math.min(5,Math.max(0,Math.floor(time+1-hit)))}
    {@const left=done===0?-29:pass[done-1]}
    <g transform="translate({r.x} {r.y})">
      {#if done<5}<clipPath id="{id}-v{j}"><rect x={left} y="-33" width={32-left} height="70"/></clipPath>
        <g clip-path="url(#{id}-v{j})">{#if r.k===0}<g transform="scale(.62 .53) translate(-148 -115)">{@render peeledOnion()}</g>{:else if r.k===1}<g transform="scale(.54 .60)">{@render pepperFlesh()}</g>{:else}<g transform="scale(.535 .38)">{@render tomato()}</g>{/if}</g>
      {/if}
      {#each [-20,-12,-4,4,12,20] as cx,i (cx)}{#if i<done || (done===5 && i===5)}
        {@const s=ease(time,Math.min(4,i)+hit,Math.min(4,i)+hit+.14)}
        {@const profile=.78+.22*Math.sin((i+.5)*Math.PI/6)}
        {@const dx=(i===5?7:-(5-i)*4.1)*s}
        <g transform="translate({cx+dx} {s*(3+i%2)}) scale({mix(.30,profile,s)} {profile}) rotate({r.k===2?-16*s:86-(40+i%3*5)*s})">{@render vegetable(r.k,0,i)}</g>
      {/if}{/each}
    </g>
  {/each}
  <g opacity={ease(p,0,.03)-ease(p,.96,.99)}><ChefKnife transform={blade(a.x,a.y,-102,.43)}/></g>
{/snippet}

{#if step===1}<FalafelPrep step={4} progress={p}/>
{:else if step===2 || step===3}{@render definitions(id)}{#if step===2}{@render skirt()}{:else}{@render season()}{/if}
{:else if step===4}{@render quarters()}
{:else if step===7}{@render sliceVeg()}{/if}
