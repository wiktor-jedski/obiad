<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilBottle,steam } from './ChickenCouscousTools.svelte';
  import { ingredients, foundations, piece, type Kind } from './ChickenBasquaiseFood.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  // Stocks of sliced ingredients stay in separate bowls. The lip is the pivot of each pour.
  const sources: Record<Kind,{x:number;y:number;k:number;start:number;end:number;spoon?:boolean}>={
    onion:{x:84,y:54,k:.53,start:.20,end:.51},pepper:{x:89,y:53,k:.55,start:.19,end:.51},
    chorizo:{x:66,y:48,k:.40,start:.01,end:.26},tomato:{x:157,y:47,k:.40,start:.20,end:.44},garlic:{x:246,y:49,k:.40,start:.37,end:.60},
    rice:{x:96,y:48,k:.65,start:.04,end:.47},paste:{x:62,y:53,k:.68,start:.02,end:.23,spoon:true},paprika:{x:128,y:50,k:.60,start:.18,end:.38,spoon:true},
    bay:{x:192,y:42,k:.35,start:.33,end:.54},thyme:{x:253,y:46,k:.38,start:.49,end:.68},
  };
  const current:Record<number,Kind[]>={8:['onion'],9:['pepper'],10:['chorizo','tomato','garlic'],11:['rice'],12:['paste','paprika','bay','thyme']};
  const times:Record<number,string>={8:'10 min',9:'5 min',10:'2–3 min'};
  const stirStart=$derived(step===12?.68:step===10?.59:.50);
  const stir=$derived(ease(p,stirStart,.95));
  const angle=$derived(2*Math.PI*stir);
  const oil=$derived(step===8||step===9?part(p,0,.26)*.31:.31);
  function utensil(kind:Kind){
    const s=sources[kind],f=part(p,s.start,s.end),side=s.x>166?-1:1,lip=(s.spoon?11:63)*s.k*side;
    const tilt=(ease(f,.04,.32)-ease(f,.79,1))*side*(s.spoon?39:45),rad=tilt*Math.PI/180;
    const x=s.x+lip-Math.cos(rad)*lip,y=s.y-Math.sin(rad)*lip-43*ease(f,.81,1);
    return {f,k:s.k,side,lip,tilt,rad,x,y,spoon:s.spoon,opacity:1-ease(f,.80,.99)};
  }
  const tools=$derived.by(()=>Object.fromEntries(current[step].map(k=>[k,utensil(k)])) as Partial<Record<Kind,ReturnType<typeof utensil>>>);
</script>

{@render burner(160,177,step===8?.54:.64)}
{@render foundations(1,1)}
{#if step>=11}
  {@const fill=step===11?ease(p,.25,.91):1}
  <ellipse cx="160" cy="93" rx={92*fill} ry={22*fill} fill={step===12?`hsl(${41-8*stir} 57% ${65-9*stir}%)`:'#dfc285'} stroke="none" opacity={fill}/>
{/if}
{#each current[step] as kind (kind)}
  {@const u=tools[kind]!}
  {#if u.opacity>0}<g transform="translate({u.x} {u.y}) rotate({u.tilt}) scale({u.k})" opacity={u.opacity}>
    {#if u.spoon}{@render spoon()}{:else}{@render bowl()}{/if}
  </g>{/if}
{/each}
{#each ingredients as s (s.key)}
  {#if s.step<=step}
    {@const u=tools[s.kind]}
    {@const fall=u?ease(u.f,.24+s.delay,.58+s.delay):1}
    {@const slide=u?ease(u.f,.15,.38+s.delay):1}
    {@const rawX=u?mix((u.spoon?8:51)*u.k*s.x,u.lip,slide):0}
    {@const rawY=u?(u.spoon?3:9)*u.k*s.y*(1-slide)-1.5:0}
    {@const startX=u?u.x+Math.cos(u.rad)*rawX-Math.sin(u.rad)*rawY:0}
    {@const startY=u?u.y+Math.sin(u.rad)*rawX+Math.cos(u.rad)*rawY:0}
    {@const rotX=s.u*Math.cos(angle)-s.v*Math.sin(angle)}
    {@const rotY=s.u*Math.sin(angle)+s.v*Math.cos(angle)}
    {@const size=s.kind==='rice'?1:.86}
    {@const shrink=s.kind==='paste'?1-stir:s.kind==='paprika'?1-.90*stir:1}
    {@const soft=s.step<step?1:stir}
    {@const coat=step===11?.34*stir:step===12?.34+.31*stir:0}
    {#if shrink>.01}<g transform="translate({mix(startX,160+84*rotX,fall)} {mix(startY,93+18*rotY,fall*fall)}) rotate({s.angle+13*Math.sin(angle)+((u?.tilt??0)*(1-fall))}) scale({mix(u?.spoon?.72:.69,1,fall)*size*shrink} {mix(u?.spoon?.72:.69,1,fall)*size*shrink*(s.kind==='onion'?1-.25*soft:1)})">
      {@render piece(s.kind,s.i,soft,coat)}
    </g>{/if}
  {/if}
{/each}
{#if oil<.3}
  <g transform="translate(159 93) scale(.75) translate(-159 -120)">{@render oilBottle(oil)}</g>
  <ellipse cx="159" cy="93" rx={4+23*ease(oil,.06,.22)} ry={1+4*ease(oil,.06,.22)} stroke="#ffe0a0" fill="none" stroke-width="1.7" opacity={ease(oil,.05,.10)-ease(oil,.20,.27)}/>
{/if}
{#if p>stirStart-.07 && p<.995}
  {@const touch=ease(p,stirStart-.065,stirStart+.015)-ease(p,.94,.995)}
  <g opacity={Math.min(1,touch*3)}><WoodenSpoon x={160+65*Math.sin(angle)} y={93+12*Math.cos(angle)-35*(1-touch)} angle={33+16*Math.sin(angle)}/></g>
{/if}
{#if times[step] && p>.61}<g opacity={ease(p,.61,.71)}>{@render clock(45,34,times[step],stir)}</g>{/if}
{#if p>.83 && step<=10}<g opacity={ease(p,.83,.94)*.57}>{@render steam(201,72,p)}</g>{/if}
