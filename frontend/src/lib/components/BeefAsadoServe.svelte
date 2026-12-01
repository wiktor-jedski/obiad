<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { joint, carving, veg, parts, roots, boardX, boardY, plateX, plateY, vegX, vegY, reduced, pan, mist } from './BeefAsadoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const edges=[76,93,109,125,141,157,173,189,205,221,240];
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const tilt=(i:number)=>-5+i*.4;
</script>

{#snippet dish()}
  <g transform="translate(160 131) scale(1.95 2.03)">{@render plate()}</g>
{/snippet}

{#if step===21}
  {@const t=9*part(p,.035,.94)}
  {@const k=Math.min(8,Math.floor(t))}
  {@const f=t-k}
  {@const done=k+Number(f>=.56)}
  {@render board()}
  <defs><g id="{id}-boardRoast" transform="translate(158 116) scale(1 .88)">{@render joint(id,1,1,true)}</g></defs>
  {#if done<9}
    <clipPath id="{id}-remain"><rect x={edges[done]} y="84" width={242-edges[done]} height="67"/></clipPath>
    <use href="#{id}-boardRoast" clip-path="url(#{id}-remain)"/>
    {#if done>0}<path d="M{edges[done]+.6} 95q5 7 5 18t-5 25Z" fill="#b57859" stroke="#845238" stroke-width=".9"/>{/if}
  {/if}
  {#each parts as i (i)}
    {#if i<done || done===9}
      {@const released=ease(t,Math.min(i,8)+.56,Math.min(i,8)+.96)}
      {@const mid=(edges[i]+edges[i+1])/2}
      {@const x=mix(mid,boardX(i),released)}
      {@const y=mix(116,boardY(i),released)}
      <g transform="translate({x} {y})">
        {#if released<1}<clipPath id="{id}-chip{i}"><rect x={edges[i]} y="82" width={edges[i+1]-edges[i]} height="66"/></clipPath><g transform="translate({-mid} -116)" opacity={1-released}><use href="#{id}-boardRoast" clip-path="url(#{id}-chip{i})"/></g>{/if}
        <g transform="rotate({tilt(i)*released}) scale({.75*released} .91)" opacity={released}>{@render carving(i)}</g>
      </g>
    {/if}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(edges[k+1],edges[Math.min(k+2,9)],ease(f,.81,1))} {82+59*(ease(f,.065,.56)-ease(f,.59,.81))}) rotate(-92) scale(.56) translate(48 22)"/></g>{/if}
{:else if step===22}
  {@const setup=ease(p,.01,.25)}
  {@const off=ease(p,.52,.62)}
  {@const bx=mix(158,116,setup)-147*off}
  {@const by=mix(116,69,setup)-48*off}
  {@const z=mix(1,.69,setup)}
  {@const boardAngle=14*setup}
  {@const rad=boardAngle*Math.PI/180}
  <g transform="translate(0 {96*(1-setup)})" opacity={setup}>{@render dish()}</g>
  {#if off<1}<g transform="translate({bx} {by}) rotate({boardAngle}) scale({z}) translate(-158 -116)" opacity={1-off}>{@render board()}</g>{/if}
  {#each parts as i (i)}
    {@const at=.185+.014*(9-i)}
    {@const slide=ease(p,at,at+.115)}
    {@const drop=ease(p,at+.115,at+.228)}
    {@const dx=mix(boardX(i)-158,98,slide)*z}
    {@const dy=mix(boardY(i)-116,43,slide)*z}
    {@const x=mix(bx+dx*Math.cos(rad)-dy*Math.sin(rad),plateX(i),drop)}
    {@const y=mix(by+dx*Math.sin(rad)+dy*Math.cos(rad),plateY(i),drop*drop)}
    <g transform="translate({x} {y}) rotate({mix(tilt(i)+boardAngle,-28+i*1.1,drop)}) scale({mix(.75*z,.91,drop)} {mix(.91*z,1,drop)})">{@render carving(i)}</g>
  {/each}
  {@const show=ease(p,.43,.56)}
  {@const leave=ease(p,.88,.97)}
  {@const srcX=239+94*(1-show)+96*leave}
  <g transform="translate({srcX} 61) scale(.95 .85)" opacity={show*(1-leave)}>{@render plate()}</g>
  {#each [false,true] as isCarrot,n (isCarrot)}
    {@const t=part(p,.55+.195*n,.745+.195*n)}
    {@const dip=ease(t,.04,.22)}
    {@const carry=ease(t,.24,.70)}
    {@const landed=ease(t,.70,.90)}
    {@const scoopX=mix(srcX+(isCarrot?9:-9),vegX(2,isCarrot),carry)}
    {@const scoopY=mix(isCarrot?64:57,vegY(2,isCarrot),carry)-34*arc(carry)}
    {#if t>0 && t<1}<g transform="translate({scoopX-19*(1-dip)+19*landed} {scoopY+4-16*(1-dip)-21*landed}) scale(1.22 .79)" opacity={Math.min(1,4*dip)*(1-landed)}>{@render slotted()}</g>{/if}
    {#each roots as i (i)}
      {@const x=scoopX+(i-2)*mix(13,9,dip)}
      {@const y=scoopY+(i%2)*mix(5,3,dip)+2*(i%2)*landed}
      <g transform="translate({x} {y}) rotate({-14+i*6}) scale({mix(.89,1,landed)})" opacity={show}>{@render veg(i,isCarrot,1)}</g>
    {/each}
  {/each}
{:else if step===23}
  {@const t=2*part(p,.025,.94)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const f=t-k}
  {@const dip=ease(f,.04,.17)}
  {@const scoop=ease(f,.16,.24)}
  {@const carry=ease(f,.25,.52)}
  {@const drizzle=ease(f,.54,.79)}
  {@const back=ease(f,.81,1)}
  {@const start=plateX(k*5)}
  {@const target=start+52*drizzle}
  {@const x=mix(mix(75,target,carry),75,back)}
  {@const y=mix(mix(53-10*(1-dip),78,carry)-17*arc(carry),43,back)-10*arc(back)}
  {@const amount=(k+drizzle)/2}
  <g transform="translate(75 53) scale(.43) translate(-146 -120)">{@render pan(0,1,.95,1,1,0,0,p)}</g>
  {@render dish()}
  {#if amount>0}<g transform="translate(78 138) scale({amount} 1)"><path d="M-8 -3q18 -8 48 -5q31 -3 60 2q20 0 29 5q3 6 -19 8q-37 7 -85 2q-29 -2 -32 -8Z" fill={reduced} stroke="none" opacity=".88"/></g>{/if}
  {#each [false,true] as c (c)}{#each roots as i (i)}<g transform="translate({vegX(i,c)} {vegY(i,c)}) rotate({-14+i*6})">{@render veg(i,c,1)}</g>{/each}{/each}
  {#each parts as i (i)}
    {@const wet=ease(k+drizzle,Math.floor(i/5)+(i%5)*.198,Math.floor(i/5)+(i%5)*.198+.16)}
    <g transform="translate({plateX(i)} {plateY(i)}) rotate({-28+i*1.1}) scale(.91 1)">
      {@render carving(i)}
      {#if wet>0}<g transform="translate(0 -8) scale({Math.sqrt(wet)} {wet})" opacity={Math.min(1,4*wet)}><path d="M-9 -5q2 -6 8 -6q4 1 7 7q4 8 2 17q-2 4 -4 -.6l-2 -8q-2 -5 -5 -2q-3 .8 -6 -3Z" fill={reduced} stroke="none"/><path d="M-6 -6q3 -3 7 1" stroke="#d28d61" stroke-width="1.5" fill="none"/></g>{/if}
    </g>
  {/each}
  {#if f>.52 && f<.82}<path d="M{x+4} {y+1} Q{x+3} {y+9} {target-1} {plateY(k*5+Math.round(4*drizzle))-10}" stroke={reduced} stroke-width={4*(ease(f,.52,.56)-ease(f,.77,.82))} fill="none"/>{/if}
  {#if p<.99}<g transform="translate({x+7} {y}) rotate({32*(ease(f,.50,.57)-ease(f,.78,.85))}) scale(.71)" opacity={1-ease(p,.94,.99)}><KitchenLadle full={scoop-drizzle} liquid={reduced}/></g>{/if}
  {@render mist(137,101,p,.58*amount)}
{/if}
