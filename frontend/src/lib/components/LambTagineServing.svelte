<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, stream } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  import { couscous } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { topping } from './RadishPieFood.svelte';
  import { vapour } from './BeefPumpkinStewFood.svelte';
  import { tagine, morsel, gravy, meat, pumpkins, fruits, hotPad } from './LambTagineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(71), drops=[0,1,2], food=['lamb','squash','fruit'] as const;
  const starts=[meat,pumpkins,fruits];
  const ends=[[[5,-5],[30,-5],[18,4]],[[16,-9],[38,.3],[4,3]],[[1,1],[24,-9],[28,5]]];
  const garnish=sites(27).sort((a,b)=>a.x-b.x);
  const frame=$derived(step===21?1:ease(p,.85,.98));
  const arrive=$derived(step===21?1:ease(p,.01,.17));
  const bx=$derived(mix(-86,76,arrive)+84*frame);
  const by=$derived(137-22*frame);
  const size=$derived(.92+.98*frame);
  const time=$derived(step===21?3:3*part(p,.19,.845));
  const batch=$derived(Math.min(2,Math.floor(time)));
  const f=$derived(time-batch);
  const served=$derived(batch+Number(f>=.17));
  const px=$derived(228+180*frame);
  const py=106, ps=.71;
  function scoop(j:number,t:number){
    const lift=ease(t,.25,.45),carry=ease(t,.33,.68),reset=ease(t,.88,1);
    const next=meat[Math.min(j+1,2)];
    return [mix(mix(px+ps*meat[j][0],bx+ends[0][j][0]*size,carry),px+ps*next[0],reset),mix(mix(py+ps*meat[j][1]-27*(1-ease(t,0,.17)),by-27,carry)-26*Math.sin(Math.PI*lift/2)*(1-carry)-14*Math.sin(Math.PI*carry),py+ps*next[1]-27,reset)];
  }
</script>

{#snippet side()}
  <!-- Steamed couscous sits beside, not underneath, the stew. -->
  <path d="M-48 2q-1 -5 5 -7q3 -6 9 -7q8 -5 14 -2q7 -2 12 4q6 2 7 8q-2 8 -14 10q-24 4 -33 -6Z" fill="#e6c27a" stroke="#b89b60" stroke-width="1"/>
  {#each grains as s (s.i)}<g transform="translate({-25+21*s.x} {-1+10*s.y-4*(1-s.x*s.x-s.y*s.y)}) rotate({s.angle}) scale(.34)">{@render couscous(.58)}</g>{/each}
{/snippet}
{#snippet sauce(t:number)}
  {#each drops as j (j)}
    {@const spread=ease(t-j,.69,.88)}
    {#if spread>0}<g transform="translate({ends[0][j][0]} {ends[0][j][1]+2}) scale({Math.sqrt(spread)})">
      <path d="M-16 0q1 -6 12 -7q9 -2 16 1q8 2 6 6q-1 5 -12 7q-17 2 -22 -3Z" fill={gravy} stroke="#99522f" stroke-width=".5"/><path d="M-12 -1q3 -3 8 -3m8 9q5 0 8 -2" fill="none" stroke="#d49150" stroke-width=".9"/>
    </g>{/if}
  {/each}
{/snippet}
{#snippet toppingBit(i:number)}
  {#if i%3===0}
    <path d="M-4.9 .8Q-4 -1.6 -.8 -2.4Q3.1 -3 4.7 -1.2Q5.4 1.2 2.5 2.2Q-1.6 3.2 -4.9 .8Z" fill="#e8c58a" stroke="#ab7b4e" stroke-width=".8"/>
    <path d="M-3.7 .6q.9 -1.2 2.8 -1.7" stroke="#bc854f" stroke-width="1.25" fill="none"/>
  {:else}{@render topping('parsley',i)}{/if}
{/snippet}

{#if step===20 && frame<1}
  <g transform="translate({82+180*frame} 106) scale(.71) translate(-160 -93)">
    <g transform="translate({-231*arrive} 0)" opacity={1-arrive}>{@render burner(160,179,0)}</g>
    <g transform="translate(366 175)">{@render hotPad()}</g>
  </g>
  <g transform="translate({px} {py}) scale({ps})"><g transform="translate(-160 -93)">{@render pot('#89735c')}</g>{@render tagine(20,1,served)}{@render vapour(p,.23)}</g>
{/if}
<g transform="translate({bx} {by}) scale({size})">{@render plate()}{@render side()}{@render sauce(time)}</g>
{#if step===20 && p>.17 && time<3}
  {@const at=scoop(batch,f)}
  {@const fill=ease(f,.17,.27)-ease(f,.68,.85)}
  {@const tip=ease(f,.65,.76)-ease(f,.85,.95)}
  <g opacity={ease(p,.17,.21)-ease(p,.83,.85)}>
    {@render stream(at[0]+5,at[1]+4,bx+ends[0][batch][0]*size,by+(ends[0][batch][1]+2)*size,gravy,4.2,ease(f,.665,.71)-ease(f,.81,.865))}
    <g transform="translate({at[0]} {at[1]}) rotate({34*tip}) scale(.88) translate(11 0)"><KitchenLadle full={fill} liquid={gravy}/></g>
  </g>
{/if}
{#each drops as j (j)}
  {@const t=time-j}
  {#if t>=.17}
    {@const at=scoop(j,Math.min(1,t))}
    {@const load=ease(t,.17,.28)}
    {#each food as kind,k (kind)}
      {@const fall=part(t,.695+.018*k,.83+.02*k)}
      {@const sx=mix(px+ps*starts[k][j][0],at[0]+(k-1)*5,load)}
      {@const sy=mix(py+ps*starts[k][j][1],at[1]-3+(k%2)*2,load)}
      <g transform="translate({mix(sx,bx+ends[k][j][0]*size,fall)} {mix(sy,by+ends[k][j][1]*size,fall*fall)}) scale({mix(ps,size*.64,fall)})">{@render morsel(kind,j,1,.28,.59)}</g>
    {/each}
  {/if}
{/each}
{#if step===21}
  {@const portion=part(p,.075,.88)}
  {@const leave=ease(p,.88,.99)}
  {@const rimX=bx+size*(-2+46*portion)}
  {@const rimY=by-50+2*Math.sin(portion*6*Math.PI)}
  {@const tilt=-.47-.22*ease(p,.01,.10)+.065*Math.sin(portion*6*Math.PI)}
  {#if leave<1}<g transform="translate({rimX+49*leave} {rimY-22*leave}) rotate({tilt*180/Math.PI}) scale(.36 .42) translate(71 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each garnish as s,k (s.i)}
    {@const trigger=.08+.72*k/(garnish.length-1)}
    {@const slip=ease(p,trigger-.08,trigger)}
    {@const fall=part(p,trigger,trigger+.13)}
    {@const launch=bx+size*(-2+46*part(trigger,.075,.88))}
    {@const dx=(25+s.y*14)*(1-slip)}
    {@const dy=s.x*3*(1-slip)}
    {@const x=fall>0?launch:rimX+dx*Math.cos(tilt)-dy*Math.sin(tilt)}
    {@const y=fall>0?by-50+2*Math.sin(part(trigger,.075,.88)*6*Math.PI):rimY+dx*Math.sin(tilt)+dy*Math.cos(tilt)}
    <g transform="translate({mix(x,bx+size*(18+22*s.x),fall)} {mix(y,by+size*(-2+7.7*s.y),fall*fall)}) rotate({s.angle+85*fall}) scale({mix(.62,1.08,fall)})">{@render toppingBit(s.i)}</g>
  {/each}
{/if}
{#if time>1}<g transform="translate({bx+18*size} {by-15*size}) scale(.67)">{@render vapour(p,.31)}</g>{/if}
