<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { curd } from './PierogiFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { herb } from './CottageCheeseAndFetaStuffedPeppersFilling.svelte';
  import { olive } from './AjiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { butterSpot, crumbs, fillet, fillets, grain, juices, restSpots, saladSpots, sprinkle, zest } from './ChickenQuinoaGreekSaladFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const tau=Math.PI*2;
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const curls=sites(22);
  type Food='feta'|'tomato'|'onion'|'mint'|'olive'|'quinoa';
  type Bite={kind:Food;i:number;x:number;y:number;s:number;a:number;sx:number;sy:number;at:number};
  const vegetables:Food[]=['tomato','onion','mint','olive'];
  const veg=vegetables.flatMap((kind,k)=>sites([12,14,15,7][k]).map(b=>{
    const angle=Math.atan2(b.y,b.x)+k*1.97,r=Math.hypot(b.x,b.y);
    return {kind,i:b.i,x:53*r*Math.cos(angle),y:11*r*Math.sin(angle)-3,s:[.84,.91,.86,.81][k],a:b.angle,sx:-17-k*22+b.x*12,sy:b.y*5-2,at:.11+.058*k+.043*b.i/[12,14,15,7][k]};
  }));
  const grains:Bite[]=grain.map(b=>({kind:'quinoa',i:b.i,x:b.x*55,y:b.y*11-3,s:.78,a:b.angle,sx:(1+b.x)*34,sy:b.y*7-1,at:.493+.148*b.i/65}));
  const bites:Bite[]=[...crumbs.map(b=>({...b,kind:'feta' as const,s:.65+.13*(b.i%4),a:(b.i%7-3)*14,sx:0,sy:0,at:0})),...veg,...grains].sort((a,b)=>a.y-b.y);
  function pose(b:Bite,fold:number,second:number){
    const y=(b.y+3)*4.7;
    const angle=Math.atan2(y,b.x),r=Math.hypot(y,b.x),pass=(angle/tau+1)%1;
    const first=ease(fold*1.4,pass,pass+.35),next=ease(second*1.55,1-pass,1.35-pass);
    const phase=angle+first*(b.i%2?.54:.73)-next*(b.i%3?.63:.84);
    return {x:r*Math.cos(phase),y:r*Math.sin(phase)/4.7-3-7*arc(first)-7*arc(next),a:b.a+first*23-next*19};
  }
  const serveX=209,serveY=137,serveSize=.93;
  const juiceX=68,juiceY=79,juiceSize=.68;
</script>

{#snippet piece(b:Bite)}
  {#if b.kind==='quinoa'}<use href="#{id}-grain"/>
  {:else if b.kind==='feta'}{@render curd()}
  {:else if b.kind==='tomato'}{@render chunk('tomato')}
  {:else if b.kind==='onion'}{@render onionBit()}
  {:else if b.kind==='mint'}{@render herb(b.i)}
  {:else if b.kind==='olive'}{@render olive()}{/if}
{/snippet}

{#snippet tossTools(t:number,reverse=false)}
  {@const enter=ease(t,0,.12)-ease(t,.86,1)}
  {@const sweep=part(t,.075,.94)}
  {@const angle=(reverse?-1:1)*tau*(1.15*sweep)}
  {#if enter>0}<g opacity={Math.min(1,enter*2)}><WoodenSpoon x={160+48*Math.cos(angle)} y={122+12*Math.sin(angle)-30*(1-enter)-8*Math.max(0,-Math.sin(angle))} angle={20+31*Math.cos(angle)}/></g>{/if}
{/snippet}

{#snippet assemble()}
  {@const dressing=step===14}
  {@const fold=dressing?1:part(p,.71,.95)}
  {@const second=dressing?part(p,.55,.88):0}
  {@const vtip=ease(p,.025,.13)-ease(p,.42,.49)}
  {@const vexit=ease(p,.39,.5)}
  {@const vrad=48*vtip*Math.PI/180}
  {@const qtip=ease(p,.42,.52)-ease(p,.68,.77)}
  {@const qexit=ease(p,.70,.78)}
  {@const qrad=-55*qtip*Math.PI/180}
  {@const qx=196+140*(1-ease(p,.365,.46))+120*qexit}
  {@const qy=59-32*(1-ease(p,.365,.46))-28*qexit}
  {@const mound=dressing?1:ease(p,.51,.73)}
  <g transform="translate(160 125)">{@render bowl()}
    {#if mound>0}<ellipse cx={10*(1-mound)} cy="-2.4" rx={56*mound} ry={12*mound} fill="#debb7f" stroke="none"/>{/if}
  </g>
  {#if !dressing}
    {#if vexit<1}<g transform="translate({118-123*vexit} {58-26*vexit}) rotate({48*vtip}) scale(.70 .83) translate(-75 0)">{@render plate()}</g>{/if}
    {#if p>.36 && qexit<1}<g transform="translate({qx} {qy}) rotate({-55*qtip}) scale(.64 .66) translate(57 0)">{@render sieve()}</g>{/if}
  {/if}
  {#each bites as b (`${b.kind}-${b.i}`)}
    {@const isGrain=b.kind==='quinoa'}
    {@const a=isGrain?qrad:vrad}
    {@const fall=b.kind==='feta'||dressing?1:part(p,b.at,b.at+.108)}
    {@const slide=ease(p,b.at-.065,b.at)}
    {@const dx=b.sx*(1-slide)}
    {@const dy=b.sy*(1-slide)}
    {@const dest=pose(b,fold,second)}
    <g transform="translate({mix((isGrain?qx:118)+dx*Math.cos(a)-dy*Math.sin(a),160+dest.x,fall)} {mix((isGrain?qy:58)+dx*Math.sin(a)+dy*Math.cos(a),125+dest.y,fall*fall)}) rotate({dest.a+(isGrain?-55*qtip:48*vtip)*(1-fall)}) scale({b.s*(.78+.22*fall)})">{@render piece(b)}</g>
  {/each}
  {#if dressing}
    {@const oil=ease(p,.042,.137)}
    {#if oil>0}<g opacity={.78*(1-.64*second)} fill="none" stroke="#e8bc5c" stroke-width="2.3"><path d="M159 120q-12 -6 -24 -2m31 6q14 2 24 -3" pathLength="1" stroke-dasharray="{oil} 2"/></g>{/if}
    <g transform="translate(0 1)">{@render oilBottle(1.48*p)}</g>
    {@const tip=ease(p,.17,.23)-ease(p,.34,.39)}
    {@const poured=ease(p,.235,.355)}
    {@const juiceLip=146}
    {#if p>.145 && p<.415}
      <g transform="translate({juiceLip+35*(1-ease(p,.145,.20))+42*ease(p,.35,.415)} {66-17*ease(p,.35,.415)}) rotate({-49*tip}) scale(.81) translate(28 0)" opacity={ease(p,.145,.185)-ease(p,.373,.415)}>{@render prepBowl('#ecd67d',1-poured)}</g>
      {@const flow=ease(p,.225,.247)-ease(p,.333,.357)}
      {#if flow>0}<path d="M146 66q-4 23 -4 55" fill="none" stroke="#eed675" stroke-width={3.5*flow}/>{/if}
    {/if}
    {@const zestTip=ease(p,.37,.45)-ease(p,.51,.57)}
    {@const exit=ease(p,.52,.60)}
    {#if p>.35 && exit<1}<g transform="translate({171+80*exit} {73-27*exit}) rotate({-49*zestTip}) scale(.69) translate(28 0)" opacity={ease(p,.35,.39)-exit}>{@render prepBowl()}</g>{/if}
    {#each curls as c (c.i)}
      {@const at=.425+.073*c.i/22}
      {@const fall=part(p,at,at+.08)}
      {@const slip=ease(p,at-.052,at)}
      {@const dx=(18+c.x*12)*(1-slip)}
      {@const dy=c.y*3*(1-slip)}
      {@const a=-49*zestTip*Math.PI/180}
      {#if p>.35}<g transform="translate({mix(171+dx*Math.cos(a)-dy*Math.sin(a),160+c.x*47+3*second,fall)} {mix(73+dx*Math.sin(a)+dy*Math.cos(a),123+c.y*9-2*arc(second),fall*fall)}) rotate({c.angle+17*second}) scale(.82)" opacity={ease(p,.35,.39)}>{@render zest(c.i)}</g>{/if}
    {/each}
    {@render tossTools(second,true)}
    {@render sprinkle(166,71,122,part(p,.857,.977))}
  {:else}{@render tossTools(fold)}{/if}
{/snippet}

{#snippet platedBase(px:number,py:number,sz:number)}
  <g transform="translate({px} {py}) scale({sz*1.36} {sz*1.88})">{@render plate()}</g>
{/snippet}

{#snippet serving()}
  {@const finishing=step===16}
  {@const stage=finishing?1:ease(p,.015,.15)}
  {@const loading=finishing?1:ease(p,.18,.44)}
  {@const clear=finishing?1:ease(p,.43,.52)}
  {@const center=finishing?ease(p,.835,.97):0}
  {@const px=mix(mix(450,serveX,stage),160,center)}
  {@const py=mix(serveY,122,center)}
  {@const sz=mix(serveSize,1.17,center)}
  {@const tilt=finishing?1:ease(p,.10,.20)-ease(p,.425,.50)}
  {@const rad=42*tilt*Math.PI/180}
  {@const sscale=mix(1,.70,stage)}
  {@const lipX=mix(231,130,stage)-135*clear}
  {@const lipY=mix(125,77,stage)-50*clear}
  {@const platesIn=finishing?1:ease(p,.41,.53)}
  {@const jx=juiceX-175*(1-platesIn)-185*center}
  {@const jy=juiceY-9*center}
  {@render platedBase(px,py,sz)}
  {#if loading>0}<ellipse cx={px-10*(1-loading)} cy={py-2} rx={72*sz*loading} ry={21*sz*loading} fill="#dcb97f" stroke="#cfac77" stroke-width="1"/>{/if}
  {#if !finishing && clear<1}<g transform="translate({lipX} {lipY}) rotate({42*tilt}) scale({sscale}) translate(-71 0)">{@render bowl()}
    {#if loading<1}<ellipse cy="-2.4" rx={56*(1-loading)} ry={12*(1-loading)} fill="#debb7f" stroke="none"/>{/if}
  </g>{/if}
  {#each bites as b (`${b.kind}-${b.i}`)}
    {@const dest=pose(b,1,1)}
    {@const at=.176+.15*(1-dest.x/64)/2+.018*(1+dest.y/15)/2}
    {@const slide=finishing?1:ease(p,at-.085,at)}
    {@const fall=finishing?1:part(p,at,at+.107)}
    {@const dx=(-71+dest.x)*sscale*(1-slide)}
    {@const dy=dest.y*sscale*(1-slide)}
    <g transform="translate({mix(lipX+dx*Math.cos(rad)-dy*Math.sin(rad),px+dest.x*1.27*sz,fall)} {mix(lipY+dx*Math.sin(rad)+dy*Math.cos(rad),py+dest.y*1.60*sz,fall*fall)}) rotate({dest.a+42*tilt*(1-fall)}) scale({b.s*mix(sscale,sz*1.04,fall)})">{@render piece(b)}</g>
  {/each}
  {#each curls as c (c.i)}
    {@const at=.182+.16*(1-c.x)/2}
    {@const slide=finishing?1:ease(p,at-.08,at)}
    {@const fall=finishing?1:part(p,at,at+.108)}
    {@const dx=(-68+c.x*47)*sscale*(1-slide)}
    {@const dy=(-2+c.y*9)*sscale*(1-slide)}
    <g transform="translate({mix(lipX+dx*Math.cos(rad)-dy*Math.sin(rad),px+(c.x*47+3)*1.27*sz,fall)} {mix(lipY+dx*Math.sin(rad)+dy*Math.cos(rad),py+(c.y*9-2)*1.6*sz,fall*fall)}) rotate({c.angle+17}) scale({.82*mix(sscale,sz,fall)})">{@render zest(c.i)}</g>
  {/each}
  {@const carries=finishing?4:4*part(p,.51,.945)}
  {@const scoops=finishing?4*part(p,.04,.83):0}
  {@const scoopN=Math.min(3,Math.floor(scoops))}
  {@const stroke=scoops-scoopN}
  {@const remaining=1-(scoopN+ease(stroke,.09,.22))/4}
  {#if center<1}<g transform="translate({jx} {jy}) scale({juiceSize} {juiceSize*1.27})">{@render plate()}{@render juices(.88*(finishing?remaining:1))}</g>{/if}
  {#each fillets as i (i)}
    {@const f=part(carries-i)}
    {@const carry=ease(f,.16,.76)}
    {@const target=saladSpots[i]}
    {@const x=mix(jx+juiceSize*restSpots[i][0],px+sz*target[0],carry)}
    {@const y=mix(jy+juiceSize*restSpots[i][1],py+sz*target[1],carry)-31*arc(carry)}
    {@const more=ease(scoops,i+.625,i+.803)}
    {#if !finishing && f>0 && f<1}
      {@const slide=ease(f,.02,.16)-ease(f,.76,.94)}
      <g transform="translate({x+7+20*(1-slide)} {y+3-10*(1-slide)}) scale(.70)" opacity={ease(f,.01,.10)-ease(f,.86,.98)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({mix(restSpots[i][2],target[2],carry)}) scale({mix(juiceSize,sz,carry)})">
      {@render fillet(id,1,1,.65)}{@render butterSpot(1,1)}
      {#if more>0}<path d="M0 -3Q-7 -7 -18 -3Q-25 1 -16 3Q-5 4 2 1Q9 0 17 4Q23 7 26 6" fill="none" pathLength="1" stroke-dasharray="{more} 2" stroke="#ecaf51" stroke-width="4.3"/>
        <path d="M-15 -1q6 -3 13 -2 m7 4 8 2" fill="none" stroke="#ffebac" stroke-width="1.7" opacity={more}/>{/if}
    </g>
  {/each}
  {#if finishing && p<.865}
    {@const carry=ease(stroke,.20,.53)-ease(stroke,.81,1)*Number(scoopN<3)}
    {@const target=saladSpots[scoopN]}
    {@const tx=px+sz*target[0]}
    {@const ty=py+sz*target[1]-3}
    {@const x=mix(jx,tx+4,carry)}
    {@const y=mix(jy-2,ty-22,carry)-21*arc(carry)-15*(1-ease(stroke,.01,.09))*(1-carry)-32*ease(p,.82,.863)}
    {@const pour=ease(stroke,.535,.72)}
    {@const filled=ease(stroke,.085,.20)-pour}
    {@const head=part(stroke,.56,.63)}
    {@const tail=part(stroke,.71,.78)}
    {#if head>tail}<path d="M{x-4} {y+3}Q{x-8} {y+11} {tx} {ty}" fill="none" stroke="#e1ab50" stroke-width="3.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({x} {y}) rotate({-26*pour}) scale(.74)" opacity={1-ease(p,.825,.865)}>{@render spoon()}
      {#if filled>0}<ellipse rx={10.9*Math.sqrt(filled)} ry={4.6*filled} fill="#e2ac53" stroke="#bf8b42" stroke-width="1"/><path d="m-6 -.5 2 -.8m4 2 2 -1" stroke="#af5635" stroke-width="1" opacity={filled}/>{/if}
    </g>
  {/if}
{/snippet}

{#if step===11 || step===14}{@render assemble()}{:else if step===15 || step===16}{@render serving()}{/if}
