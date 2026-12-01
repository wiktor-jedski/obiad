<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shells } from './CrackedEgg.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { onionMoon } from './GyrosWithPastaAndVegetablesFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { pepperHalf } from './StuffedPepperFood.svelte';
  import { mushroomSection } from './SoupPrep.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { marinating, measure, landed, type Vegetable } from './SzechuanBeefFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=[-11,-9,-6,-3,0,3,5,8,11];
  const measures=[
    {from:0,to:.14,x:134,tx:134,color:'#fff6dc',size:.59,dry:true},
    {from:.14,to:.265,x:162,tx:156,color:'#b17a35',size:.72,dry:false},
    {from:.5,to:.61,x:162,tx:155,color:'#fff9e8',size:.93,dry:true},
    {from:.61,to:.715,x:180,tx:174,color:'#fff9e8',size:.93,dry:true},
    {from:.715,to:.815,x:150,tx:147,color:'#e6c261',size:.96,dry:false},
  ];
  type Food={kind:Vegetable; x:number; y:number; edges:number[]; top:number; bottom:number};
  const foods:Food[]=[
    {kind:'onion',x:84,y:112,edges:[-26,-8,8,26],top:-31,bottom:3},
    {kind:'carrot',x:167,y:100,edges:[-34,-12,4,19,33],top:-10,bottom:10},
    {kind:'pepper',x:219,y:142,edges:[-33,-10,11,34],top:-15,bottom:15},
    {kind:'celery',x:108,y:143,edges:[-35,-14,5,23,36],top:-10,bottom:8},
    {kind:'mushroom',x:242,y:112,edges:[-23,0,25],top:-35,bottom:1},
  ];
  const cuts=foods.flatMap(f=>f.edges.slice(1,-1).map((edge,i)=>({f,edge,i})));
  const aromatics=[{kind:'garlic',x:101},{kind:'ginger',x:202}] as const;
  const columns=[-30,-16,-8,0,8,16,30], rows=[-38,-17,-7,3,16];
  const strokes=aromatics.flatMap(({x})=>[
    ...columns.slice(1,-1).map(edge=>({x:x+edge,y:145,angle:-97,raise:46,size:.60})),
    ...rows.slice(1,-1).map(edge=>({x:x+34,y:128+edge,angle:-195,raise:17,size:.98})),
  ]);
</script>

{#snippet seasonBeef()}
  {@const salt=landed(part(p,0,.14))}
  {@const sesame=landed(part(p,.14,.265))}
  {@const pepper=part(p,.265,.365)}
  {@const egg=part(p,.365,.50)}
  {@const white=ease(egg,.36,.78)}
  {@const fold=part(p,.815,.98)}
  {@const blend=ease(fold,0,.89)}
  {@const turn=fold*Math.PI*4}
  {@const reach=ease(fold,0,.11)-ease(fold,.86,1)}
  <ellipse cx="156" cy="183" rx="69" ry="6" fill="#8e7865" stroke="none" opacity=".26"/>
  <g transform="translate(156 124) scale(1.18 1.09)">{@render marinating(blend,turn)}</g>
  {#if sesame>0}<ellipse cx="156" cy="125" rx={10*sesame} ry={3.5*sesame} fill="#c68c41" opacity={.88*(1-blend)} stroke="none"/>{/if}
  {#if white>0}<path transform="translate(182 122) scale({white})" d="M-24 0q1 -6 15 -7q12 1 17 -2q13 -3 20 2q6 4 -4 7q-9 5 -19 3q-11 0 -19 1q-9 0 -10 -4Z" fill="#ebe1b6" stroke="#cabb91" stroke-width="1" opacity={.86*(1-blend)}/>{/if}
  {#each grains as x,i (x)}
    <path d="m{134+x} {124+(i*7%8)-4} 2 -1 .8 1.5 -1.7 1Z" fill="#fff6d8" stroke="#bdaf96" stroke-width=".45" opacity={salt*(1-blend)}/>
    <circle cx={167+x*1.3} cy={123+(i*5%7)-3} r="1.3" fill="#bfae86" stroke="#958568" stroke-width=".4" opacity={landed(pepper)*(1-blend)}/>
  {/each}
  {#each measures as m (m.from)}
    {@const t=part(p,m.from,m.to)}
    {#if m.from>=.5 && landed(t)>0}
      {#if m.dry}<path transform="translate({m.tx} 124) scale({Math.sqrt(landed(t))*(1-blend)})" d="M-14 2q0 -5 5 -5q2 -5 8 -4q5 -2 8 3q7 1 7 6q-15 4 -28 0Z" fill={m.color} stroke="#cfbea1" stroke-width="1"/>
      {:else}<ellipse cx={m.tx} cy="123" rx={11*landed(t)} ry={4*landed(t)} fill={m.color} opacity={.74*(1-blend)} stroke="none"/>{/if}
    {/if}
    {#if p>=m.from && t<1}{@render measure(t,m.x,91,m.tx,124,m.color,m.size,m.dry)}{/if}
  {/each}
  {#if pepper>0 && pepper<1}
    <g opacity={ease(pepper,0,.07)-ease(pepper,.80,1)}>{@render shaker(166,true,pepper)}</g>
    {#each grains as x,i (x)}
      {@const fall=part(pepper,.10+i*.047,.40+i*.047)}
      {#if fall>0 && fall<1}<circle cx={166+x*fall} cy={mix(65,124,fall*fall)} r="1.3" fill="#dbca9f" stroke="#928368" stroke-width=".45"/>{/if}
    {/each}
  {/if}
  {#if egg>0 && egg<1}
    {@const flow=ease(egg,.30,.41)-ease(egg,.64,.78)}
    {@const opening=ease(egg,.17,.43)}
    {@const exit=ease(egg,.63,.93)}
    <g opacity={1-exit}>
      {#if flow>0}<path d="M{179+5*opening} {63-54*exit} Q175 74 181 92 Q188 109 181 122" fill="none" stroke="#ece1b4" stroke-width={5.5*flow}/>{/if}
      {#if opening>0}<ellipse cx={179+13*opening+21*exit} cy={59-54*exit} rx={8*opening} ry={9*opening} fill="#e9a23c" stroke="#bd8137" stroke-width="1.2"/>{/if}
    </g>
    {@render shells(egg)}
  {/if}
  {#if reach>0}<g opacity={Math.min(1,reach*3)}><WoodenSpoon x={158+43*Math.sin(turn)} y={124+7*Math.cos(turn)-41*(1-reach)} angle={33+15*Math.sin(turn)}/></g>{/if}
{/snippet}

{#snippet minceAromatics()}
  {@const clock=strokes.length*part(p,.035,.94)}
  {@const index=Math.min(strokes.length-1,Math.floor(clock))}
  {@const phase=clock-index}
  {@const pose=strokes[index]}
  {@const next=strokes[Math.min(index+1,strokes.length-1)]}
  {@const travel=ease(phase,.78,1)}
  {@const press=ease(phase,.10,.53)-ease(phase,.60,.83)}
  <g transform="translate(262 40) scale(.60)">{@render marinating(1)}</g>
  {@render board()}
  {#each aromatics as item,h (item.kind)}
    {@const local=clock-h*(strokes.length/2)}
    <g transform="translate({item.x} 128)">
      <defs>
        <g id="{id}-{item.kind}">
          {#if item.kind==='garlic'}<g transform="scale(1.38)">{@render garlic()}</g>
          {:else}
            <path d="M-25 -5q2 -8 12 -9l4 -11q9 -5 16 1l-1 10q8 -3 13 1l4 7q8 6 1 12q-5 5 -14 2q-8 9 -20 2q-14 3 -18 -3q-2 -6 3 -12Z" fill="#d5aa64" stroke="#84603b"/>
            <path d="M-24 -4q5 -7 11 -3l3 5q-5 6 -13 4Z" fill="#f3d996" stroke="#a98149" stroke-width="1.3"/>
            <path d="M-7 -16l5 4m15 2l5 3m-16 9l4 1" stroke="#a9824c" stroke-width="1.4" fill="none"/>
          {/if}
        </g>
        <mask id="{id}-{item.kind}-flesh" style="mask-type:alpha"><use href="#{id}-{item.kind}"/></mask>
      </defs>
      {#each columns.slice(1) as right,c (right)}
        {@const left=columns[c]}
        {@const slice=ease(local,Math.min(c,4)+.53,Math.min(c,4)+.88)}
        {#each rows.slice(1) as bottom,r (bottom)}
          {@const top=rows[r]}
          {@const chip=ease(local,5+Math.min(r,2)+.53,5+Math.min(r,2)+.88)}
          {@const dx=(c===5?3:-(5-c)*2)*slice+((r*7+c*3)%7-3)*chip}
          {@const dy=((r===3?4:-(3-r)*3.1)+(c*7+r)%3-1)*chip}
          <clipPath id="{id}-{h}-{c}-{r}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
          <g transform="translate({dx} {dy}) rotate({((c*17+r*11)%25-12)*chip} {(left+right)/2} {(top+bottom)/2})" clip-path="url(#{id}-{h}-{c}-{r})">
            <use href="#{id}-{item.kind}"/>
            <g mask="url(#{id}-{item.kind}-flesh)" fill="none" stroke={h?'#99703c':'#af9064'} stroke-width="1.4">
              {#if c<5 && slice>0}<path d="M{right-.7} {top} V{bottom}" opacity={slice}/>{/if}
              {#if r<3 && chip>0}<path d="M{left} {bottom-.7} H{right}" opacity={chip}/>{/if}
            </g>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.99}
    <g opacity={1-ease(p,.94,.99)}>
      <ChefKnife transform="translate({mix(pose.x,next.x,travel)} {mix(pose.y,next.y,travel)-mix(pose.raise,next.raise,travel)*(1-press)}) rotate({mix(pose.angle,next.angle,travel)}) scale({mix(pose.size,next.size,travel)}) translate(48 22)"/>
    </g>
  {/if}
{/snippet}

{#snippet whole(kind:Vegetable)}
  {#if kind==='onion'}<g transform="scale(1.6 1.39)">{@render onionMoon()}</g>
  {:else if kind==='carrot'}<g transform="translate(-33 0) scale(.46 .64)">{@render carrot()}</g>
  {:else if kind==='pepper'}<g transform="scale(.60 .45)">{@render pepperHalf(id+'-pepper')}</g>
  {:else if kind==='celery'}
    <path d="M-32 -4 Q-14 -1 9 -5 L32 -8 Q35 -7 33 -3 L14 2 Q-10 5 -29 4 Q-35 2 -32 -4Z" fill="#adc680" stroke="#67864e" stroke-width="1.3"/>
    <path d="M-28 1 Q-6 2 11 -2L30 -6 M-31 -2 Q-16 0 0 -2" fill="none" stroke="#e1e9ab" stroke-width="1.5"/>
    <path d="M-31 -2 Q-34 2 -30 4 Q-27 4 -24 2" fill="none" stroke="#8ea35c" stroke-width="1.2"/>
  {:else}<g transform="scale(.86 .8)">{@render mushroomSection()}</g>{/if}
{/snippet}

{#snippet cutVegetables()}
  {@const clock=cuts.length*part(p,.035,.94)}
  {@const k=Math.min(cuts.length-1,Math.floor(clock))}
  {@const phase=clock-k}
  {@const active=cuts[k]}
  {@const next=cuts[Math.min(k+1,cuts.length-1)]}
  {@const travel=ease(phase,.78,1)}
  {@const down=ease(phase,.07,.53)-ease(phase,.60,.84)}
  {@render board()}
  {#each foods as f (f.kind)}
    {@const start=cuts.findIndex(c=>c.f===f)}
    {@const count=f.edges.length-2}
    {@const local=clock-start}
    {@const done=Math.max(0,Math.min(count,Math.floor(local+.47)))}
    <g transform="translate({f.x} {f.y})">
      <defs><g id="{id}-{f.kind}">{@render whole(f.kind)}</g><mask id="{id}-{f.kind}-mask" style="mask-type:alpha"><use href="#{id}-{f.kind}"/></mask></defs>
      {#if done<count}
        <clipPath id="{id}-{f.kind}-rest"><rect x={f.edges[done]} y="-41" width="84" height="72"/></clipPath>
        <use href="#{id}-{f.kind}" clip-path="url(#{id}-{f.kind}-rest)"/>
      {/if}
      {#each f.edges.slice(1) as right,i (right)}
        {#if i<done || done===count}
          {@const away=ease(local,Math.min(i,count-1)+.53,Math.min(i,count-1)+.91)}
          {@const left=f.edges[i]}
          <clipPath id="{id}-{f.kind}-{i}"><rect x={left} y="-41" width={right-left} height="72"/></clipPath>
          <g transform="translate({(i===count?4:-(count-i)*3.9)*away} {(i%2?2:-1.6)*away})">
            <use href="#{id}-{f.kind}" clip-path="url(#{id}-{f.kind}-{i})"/>
            {#if i<count}<path d="M{right-1.1} -36 v60" mask="url(#{id}-{f.kind}-mask)" stroke={f.kind==='carrot'?'#ffc070':f.kind==='pepper'||f.kind==='celery'?'#dce8ac':'#dfc99e'} stroke-width="2.1" opacity={away}/>{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.99}
    {@const x=mix(active.f.x+active.edge,next.f.x+next.edge,travel)}
    {@const raised=mix(active.f.y+active.f.top-8,next.f.y+next.f.top-8,travel)}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({x} {mix(raised,active.f.y+active.f.bottom,down)}) rotate(-103) scale(.51) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}{@render seasonBeef()}{:else if step===3}{@render minceAromatics()}{:else if step===4}{@render cutVegetables()}{/if}
