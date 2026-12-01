<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { rice } from './ChineseTomatoEggStirFryFood.svelte';
  import { bean } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { thigh, joints, seasonedStock, sauce } from './PolloEnSalsaFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const plates=[{x:89,y:155},{x:231,y:132}];
  const beans=sites(18);
  const carry=$derived(part(p,.02,.50)*4);
  const spoonful=$derived(part(p,.51,.95)*2);
  const focus=$derived(ease(p,.945,1));
  const source={x:76,y:58,k:.65};
  const sources=joints.map(j=>({x:source.x+(j.x-160)*source.k,y:source.y+(j.y+1-96)*source.k}));
  function chickenPose(i:number){
    const plate=plates[i>>1],side=i%2?1:-1,flight=ease(carry,i+.16,i+.72);
    return {x:mix(sources[i].x,plate.x+side*17,flight),y:mix(sources[i].y,plate.y-6+side*3,flight)-25*Math.sin(flight*Math.PI),a:mix(joints[i].a,side*11,flight),k:mix(.65*.88,.87,flight),ky:mix(.65*.55,.85,flight)};
  }
</script>

<g transform="translate(160 {142-14*focus}) scale({1+.045*focus}) translate(-160 -142)">
  <g transform="translate({source.x} {source.y}) scale({source.k}) translate(-160 -96)" opacity={1-focus}>
    <Cooker display="END"><g transform="translate(160 96) scale({1-.065*spoonful} {1-.115*spoonful}) translate(-160 -96)">{@render seasonedStock(1,1)}</g></Cooker>
  </g>
  {#each plates as dish,n (dish)}
    {@const wet=ease(spoonful,n+.605,n+.79)}
    <g transform="translate({dish.x} {dish.y})">
      <g transform="scale(.80 1.17)">{@render plate()}</g>
      <g transform="translate(-5 -3) scale(1.05 .78)">{@render rice()}</g>
      {#each beans as b (b.i)}<g transform="translate({21+26*b.x} {1+10*b.y}) rotate({b.angle}) scale(.75)">{@render bean(b.i)}</g>{/each}
      {#if wet>0}
        <g transform="translate({mix(-15,0,wet)} -3) scale({Math.sqrt(wet)} {wet})">
          <path d="M-42 -2 Q-38 -10 -21 -11 Q-6 -15 7 -10 Q22 -11 31 -6 Q44 -5 43 2 Q41 9 23 10 Q7 16 -9 12 Q-24 13 -35 8 Q-46 6 -42 -2Z" fill={sauce} stroke="#894324" stroke-width="1.15"/>
          <path d="M-34 2 q3 4 10 5 m40 2 11 -3" fill="none" stroke="#e58d52" stroke-width="1.45"/>
        </g>
      {/if}
    </g>
  {/each}
  {#each joints as joint,i (joint)}
    {@const m=chickenPose(i)}
    {@const n=i>>1}
    {@const gloss=ease(spoonful,n+.58+(i%2)*.10,n+.70+(i%2)*.10)}
    <g transform="translate({m.x} {m.y}) rotate({m.a}) scale({m.k} {m.ky})">
      {@render thigh(1,1,1)}
      {#if gloss>0}
        <g opacity={gloss} transform="scale({Math.sqrt(gloss)} {gloss})"><path d="M-14 -2 Q-11 -7 -3 -7 Q3 -10 9 -7 Q16 -8 17 -4 Q16 -.5 11 0 Q7 1 4 6 Q1 9 -1 5 Q0 2 -4 3 Q-12 5 -14 -2Z" fill={sauce} stroke="none"/><path d="M-10 -3 q4 -2.7 8 -2.3 m6 .7 3 -.6" stroke="#eea263" stroke-width="1.7" fill="none"/></g>
      {/if}
    </g>
  {/each}
  {#if p<.51}
    {@const i=Math.min(3,Math.floor(carry))}
    {@const f=carry-i}
    {@const m=chickenPose(i)}
    {@const next=sources[Math.min(3,i+1)]}
    {@const back=ease(f,.79,1)}
    <g transform="translate({mix(m.x,next.x,back)} {mix(m.y,next.y-9,back)-20*Math.sin(Math.PI*back)-9*(1-ease(f,0,.15))}) scale(.69)" opacity={1-ease(p,.497,.51)}>{@render tongs(1-ease(f,.03,.16)+ease(f,.72,.79))}</g>
  {:else if p<.959}
    {@const n=Math.min(1,Math.floor(spoonful))}
    {@const f=spoonful-n}
    {@const dish=plates[n]}
    {@const across=ease(f,.17,.54)}
    {@const back=ease(f,.80,1)}
    {@const sweep=ease(f,.57,.76)}
    {@const endX=dish.x-16+32*sweep}
    {@const endY=dish.y-11+6*sweep}
    {@const x=mix(mix(source.x,endX-9,across),source.x,back)}
    {@const y=mix(mix(58-8*(1-ease(f,.01,.12)),endY-25,across)-24*Math.sin(across*Math.PI),50,back)-11*Math.sin(back*Math.PI)}
    {@const angle=36*(ease(f,.49,.59)-ease(f,.76,.82))}
    {@const head=part(f,.555,.605)}
    {@const tail=part(f,.744,.80)}
    {#if head>tail}
      {@const lx=x+11*Math.cos(angle*Math.PI/180)}
      {@const ly=y+11*Math.sin(angle*Math.PI/180)}
      <path d="M{mix(lx,endX,tail)} {mix(ly,endY,tail)} L{mix(lx,endX,head)} {mix(ly,endY,head)}" stroke={sauce} stroke-width="4.9" fill="none"/>
    {/if}
    <g transform="translate({x} {y}) rotate({angle}) scale(.87) translate(11 1)" opacity={ease(p,.51,.52)-ease(p,.943,.959)}><KitchenLadle full={ease(f,.11,.17)-ease(f,.555,.76)} liquid={sauce}/></g>
  {/if}
  {#each plates as dish,i (dish)}
    <g opacity={.45*ease(carry,2*i+.63,2*i+1.3)}>{@render steam(dish.x,dish.y-21,p)}</g>
  {/each}
</g>
