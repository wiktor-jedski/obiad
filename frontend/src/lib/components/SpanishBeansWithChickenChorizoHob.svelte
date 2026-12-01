<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl,spoon,part,mix,ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { pan,clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { liquid,point } from './MolassesBakedBeansFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { lid,bubbles,cupPour,stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { beds,bundle,joint,joints,morsel,plateSites,type Piece } from './SpanishBeansWithChickenChorizoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const spice=sites(35);
  const target=[[-31,4],[33,-3]];
  const scoops=target.map(([x,y],j)=>{
    const dist=(s:Piece)=>(s.x-x)**2+5*(s.y-y)**2;
    const food=beds.flatMap((bed,k)=>bed.filter(s=>(s.x>0)===!!j).sort((a,b)=>dist(a)-dist(b)).slice(0,[4,1,2,1,2,2][k]));
    const layout=sites(food.length);
    return food.map((s,i)=>({s,site:layout[i]}));
  });
  const selected=new Map(scoops.flatMap((batch,j)=>batch.map(({s})=>[s,j] as const)));
  const fill=$derived(step<6?0:step===6?ease(p,.22,.78):1);
  const cook=$derived(step<8?0:step===8?ease(p,.36,.95):1);
  const rootCook=$derived(step<12?0:step===12?ease(p,.05,.95):1);
  const wilt=$derived(step===16?ease(p,.04,.45):0);
  const frame=$derived(step===10?ease(p,.04,.26):step===16?ease(p,.435,.56):0);
  const px=$derived(159-frame*(step===10?61:70));
  const py=$derived(103+frame*(step===10?7:1));
  const zoom=$derived(1-frame*(step===10?.31:.33));
  const plateX=241;
  const broth=$derived(`hsl(${35-9*cook-6*rootCook} ${53+4*rootCook}% ${65-15*cook-5*rootCook}%)`);
  const hob=$derived(step<7?0:step===7?ease(p,.02,.40):step===8?1-.69*ease(p,.025,.27):.31);
  const boil=$derived(step===7?ease(p,.25,.93):step===8?1-.72*ease(p,.06,.33):step>8?.29:0);
  const serving=$derived(2*part(p,.56,.98));
  const lidLift=$derived(step===8?1-ease(p,.23,.49):step===10?ease(p,.01,.23):1);
  const transfer=(i:number)=>part(4*part(p,.25,.958)-i);
  const picked=(s:Piece)=>{const j=selected.get(s); return step===16 && j!==undefined && serving-j>.13};
  function amount(k:number){
    const n=[5,5,11,11,15,15][k];
    if(step!==n)return step>n?1:-1;
    const start=[0,.222,.008,.485,.008,.485][k];
    const end=[.242,.410,.51,.965,.51,.965][k];
    return p>=start?part(p,start,end):-1;
  }
  function source(t:number){
    const enter=ease(t,0,.18),exit=ease(t,.78,1);
    return {x:-22-10*(1-enter)-10*exit,y:-43-9*(1-enter)-6*exit,a:24*(ease(t,.12,.32)-ease(t,.78,.94)),alpha:1-exit};
  }
</script>

{#snippet foodBatch(k:number)}
  {@const t=amount(k)}
  {#if t>=0}
    {@const useBowl=k===0||k===5}
    {@const rim=useBowl?71:86}
    {@const src=source(t)}
    {@const size=.59}
    {#if t<1}<g transform="translate({src.x} {src.y}) rotate({src.a}) scale({size}) translate({-rim} 0)" opacity={src.alpha}>
      {#if useBowl}{@render bowl()}{:else}{@render plate()}{/if}
    </g>{/if}
    {#each beds[k] as s (s.i)}
      {#if !picked(s)}
        {@const at=.27+.35*s.i/Math.max(1,beds[k].length-1)}
        {@const slide=ease(t,at-.14,at)}
        {@const fall=part(t,at,at+.18)}
        {@const from=point(src.x,src.y,size,src.a,(s.x*.75-rim)*(1-slide),s.y*.64*(1-slide))}
        <g transform="translate({mix(from[0],s.x,fall)} {mix(from[1],s.y,fall*fall)}) rotate({s.a+src.a*(1-fall)}) scale({s.size*mix(.68,1,fall)})">
          {@render morsel(id,s,k<2?cook:rootCook,wilt)}
        </g>
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet bouquet()}
  {@const t=step>5?1:part(p,.395,.563)}
  {#if t>0}
    {@const carry=ease(t,.07,.63)}
    {@const exit=ease(t,.69,.97)}
    {@const x=mix(85,-52,carry)}
    {@const y=mix(-61,4,carry)-12*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({-17+13*carry}) scale({.75-.19*carry})" opacity={ease(t,0,.10)}>{@render bundle(1,1,cook)}</g>
    {#if t<1}<g transform="translate({x-6+20*exit} {y-34*exit}) scale(.64)" opacity={ease(t,0,.07)-exit}>{@render tongs(ease(t,.63,.74))}</g>{/if}
  {/if}
{/snippet}
{#snippet paprika()}
  {@const t=step>5?1:part(p,.535,.709)}
  {#if t>0 && fill<1}
    {@const tilt=ease(t,.12,.33)-ease(t,.76,.93)}
    {@const leave=ease(t,.78,1)}
    {@const x=17+15*leave}
    {@const y=-31-8*(1-ease(t,0,.14)+leave)}
    {#if leave<1}<g transform="translate({x} {y}) rotate({-42*tilt}) scale(.82)" opacity={ease(t,0,.08)-leave}>{@render spoon()}
      {#if t<.69}<path d="M-12 2q2 -8 12 -9q7 -.3 10 2q-4 6 -19 8Z" fill="#b34328" stroke="#8d3c25" stroke-width="1" opacity={1-ease(t,.27,.68)}/>{/if}
    </g>{/if}
    {#each spice as s (s.i)}
      {@const at=.29+.35*s.i/spice.length}
      {@const f=part(t,at,at+.13)}
      {#if t>=at}<ellipse cx={mix(x-6+3*s.x,6+27*s.x,f)} cy={mix(y+3+2*s.y,1+5*s.y,f*f)} rx="1.7" ry="1.1" fill="#ac3e24" stroke="none" opacity={1-fill}/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet thighs()}
  {@const t=step===5?part(p,.69,.975):1}
  {#if step<=10 && (step!==5 || p>=.69)}
    {@const src=source(t)}
    {#if t<1}<g transform="translate({src.x} {src.y}) rotate({src.a}) scale(.62 .74) translate(-86 0)" opacity={src.alpha}>{@render plate()}</g>{/if}
    {#each joints as s,i (s)}
      {@const at=.29+i*.11}
      {@const slide=ease(t,at-.14,at)}
      {@const f=part(t,at,at+.18)}
      {@const from=point(src.x,src.y,.62,src.a,(plateSites[i][0]-86)*(1-slide),plateSites[i][1]*1.18*(1-slide))}
      {#if step!==10 || transfer(i)<=.20}<g transform="translate({mix(from[0],s[0],f)} {mix(from[1],s[1],f*f)}) rotate({s[2]+src.a*(1-f)}) scale({mix(.65,.93,f)})">{@render joint(id,cook)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet boilSurface()}
  {#if boil>0}
    {@render bubbles(p*(.65+boil),0,0,73,15,.40+.58*boil)}
    {#if boil>.30}
      {#each [-58,-39,-18,3,24,44,61] as x,i (x)}
        {@const phase=(p*4+i*.37)%1}
        {@const r=(2.7+3.4*Math.sin(Math.PI*phase))*boil}
        <g transform="translate({x} {7*Math.sin(i*12)-phase*2})" opacity={ease(boil,.30,.83)*(1-ease(phase,.78,1))}>
          <ellipse rx={r} ry={r*.67} fill="#eac88d" stroke="#a47c51" stroke-width="1.2"/>
          <path d="M{-r*.65} 0q{r*.16} {-r*.55} {r*.78} {-r*.45}" fill="none" stroke="#fff1ce" stroke-width="1.3"/>
        </g>
      {/each}
    {/if}
    <g opacity={.27+.54*boil}>{@render steam(-43,-19,p)}{@render steam(31,-16,p+.37)}</g>
  {/if}
{/snippet}

{#snippet liftThighs()}
  {#each joints as s,i (s)}
    {@const t=transfer(i)}
    {@const carry=ease(t,.20,.75)}
    {@const fromX=px+zoom*s[0]}
    {@const fromY=py+zoom*s[1]}
    {@const x=mix(fromX,plateX+plateSites[i][0]*.85,carry)}
    {@const y=mix(fromY,139+plateSites[i][1]*.83,carry)-43*Math.sin(Math.PI*carry)}
    {#if t>.20}<g transform="translate({x} {y}) rotate({s[2]}) scale({mix(.93*zoom,.75,carry)})">{@render joint(id,1)}</g>{/if}
    {#if t>0 && t<1}
      {@const withdraw=ease(t,.84,1)}
      <g transform="translate({x+13*withdraw} {y-28*(1-ease(t,0,.13)+withdraw)}) scale(.72)" opacity={ease(t,0,.10)-withdraw}>{@render tongs(1-ease(t,.11,.20)+ease(t,.75,.84))}</g>
    {/if}
  {/each}
{/snippet}

{#snippet serve()}
  {@const bx=231}
  {@const by=130}
  {@const amount=(ease(serving,.56,.82)+ease(serving,1.56,1.82))/2}
  <g transform="translate({bx} {by}) scale(1.02 1.01)" opacity={frame}>
    {@render bowl()}
    {#if amount>0}<ellipse cx={-19*(1-amount)} cy={4*(1-amount)} rx={63*Math.sqrt(amount)} ry={13.7*amount} fill={broth} stroke="none"/><path d="M-47 -2q8 -3 18 -3m43 13q9 .6 16 -2" fill="none" stroke="#e8b47d" opacity={amount} stroke-width="1.4"/>{/if}
  </g>
  {#each scoops as batch,j (batch)}
    {@const t=part(serving-j)}
    {@const catchFood=ease(t,.13,.24)}
    {@const across=ease(t,.245,.49)}
    {@const pour=ease(t,.55,.80)}
    {@const back=ease(t,.81,.99)}
    {@const tx=px+zoom*target[j][0]}
    {@const ty=py+zoom*target[j][1]}
    {@const x=mix(tx,bx+(j?19:-19),across)-19*back}
    {@const y=mix(ty-28*(1-ease(t,.015,.13)),by-34,across)-28*Math.sin(Math.PI*across)-29*back}
    {@const tilt=41*(ease(t,.48,.61)-ease(t,.80,.91))}
    {#if t>0 && t<1}
      {@render stream(x+6,y+3,x+8,by,broth,5,ease(t,.54,.61)-ease(t,.74,.82))}
      <g transform="translate({x} {y}) rotate({tilt}) scale(.97) translate(11 1)" opacity={ease(t,0,.045)-ease(t,.92,1)}><KitchenLadle full={catchFood*(1-pour)} liquid={broth}/></g>
    {/if}
    {#if t>.13}
      {#each batch as item (item.s)}
        {@const s=item.s}
        {@const b=item.site}
        {@const f=ease(t,.55+.07*Math.abs(b.x),.76+.06*Math.abs(b.y))}
        {@const sx=mix(px+zoom*s.x,x+b.x*9,catchFood)}
        {@const sy=mix(py+zoom*s.y,y+b.y*2-2,catchFood)}
        <g transform="translate({mix(sx,bx+(j?22:-20)+b.x*28,f)} {mix(sy,by+b.y*8,f*f)}) rotate({s.a+tilt*(1-f)}) scale({s.size*mix(zoom,.54,catchFood)*(1-f)+s.size*.84*f})">{@render morsel(id,s,1,1)}</g>
      {/each}
    {/if}
  {/each}
  {#if amount>0}<g opacity={amount*.65}>{@render steam(bx,by-17,p)}</g>{/if}
{/snippet}

{#if step===10}<g transform="translate({plateX} 140) scale(.82 1.10)" opacity={frame}>{@render plate()}</g>{/if}
<g transform="translate({px} {py}) scale({zoom})">
  {@render burner(0,77,hob)}{@render pan(0,0,'#846d60')}
  {#if fill>0}{@render liquid(fill,broth,1,14)}{/if}
  {@render foodBatch(0)}{@render foodBatch(1)}{@render bouquet()}{@render paprika()}{@render thighs()}
  {#if fill>0}{@render liquid(fill,broth,fill*(.80-.36*cook),14)}{/if}
  {@render foodBatch(2)}{@render foodBatch(3)}{@render foodBatch(4)}{@render foodBatch(5)}
  {@render boilSurface()}
  {#if lidLift<1}<g transform="translate({24*lidLift} {-46*lidLift}) rotate({6*lidLift}) scale(.87 .97)" opacity={1-ease(lidLift,.71,1)}>{@render lid()}</g>{/if}
</g>
{#if step===6 && p<.99}<g opacity={1-ease(p,.84,.99)}>{@render cupPour(p,184,47,175,104,'#d7bd85',1,.84)}</g>{/if}
{#if step===8 && p>.28}<g opacity={ease(p,.28,.40)}>{@render clock(261,49,'45 min',part(p,.41,.97))}</g>
{:else if step===10}{@render liftThighs()}
{:else if step===12}{@render clock(254,44,'30 min',part(p,.03,.95))}
{:else if step===16}
  {#if p<.53}<g opacity={1-ease(p,.436,.53)}>{@render clock(252,42,'5 min',part(p,.02,.43))}</g>{/if}
  {#if frame>0}{@render serve()}{/if}
{/if}
