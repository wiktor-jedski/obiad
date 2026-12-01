<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, bowl, spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bonnet, bonnetCap } from './MangoChowFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shrimp, shells } from './JamaicanPepperShrimpFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const produce=[{x:100,rx:17,n:4,start:0},{x:212,rx:23,n:6,start:4}];
  const rows=[104,141], crumbs=[0,1,2], cuts=Array.from({length:6},(_,i)=>i);
  const spices=['#ddbc77','#c24d23','#714934'];
  const spicesX=[121,176,223];
  const granules=sites(18), pepperChips=sites(15);
  const chilliDish={x:105,y:64,r:67,s:.49};
  const onionBits=[119,132,146,159,173,184].flatMap(site=>[0,1,2,3,4,5].map(b=>({x:site-15+(b%2)*3,y:123+Math.floor(b/2)*8+(b%2?7:-2),a:b%2?21:-14})));
</script>

{#snippet garlic()}
  <path d="M-16 4 Q-14 -7 -3 -12 Q3 -14 11 -16 Q8 -10 14 -5 Q23 3 12 10 Q5 16 -7 13 Q-15 12 -16 4Z" fill="#f2e3b9" stroke="#9f855c" stroke-width="1.5" />
  <path d="M-11 5 Q-8 -5 5 -10 M-5 10 Q2 9 10 1" fill="none" stroke="#d7c292" stroke-width="1.5" />
{/snippet}

{#snippet glove()}
  <!-- Empty nitrile glove laid flat, with an open, folded cuff. -->
  <path d="M-14 11 q1 -6 -4 -14 l-5 -9 q-2 -4 1 -5 q2 -1 4 2 l6 8 -4 -17 q0 -4 3 -4 q2 0 3 4 l4 13 -1 -19 q0 -4 3 -4 q3 0 3 4 l1 18 2 -16 q1 -4 4 -3 q2 .7 1.6 4 l-1.6 18 3 -8 q2 -4 5 -2 q2 1 0 5 l-6 15 q-3 6 -2 12Z" fill="#8ac6c5" stroke="#4d8386" stroke-width="1.4" />
  <path d="m-15 10 19 2 -1 5 -19 -2Z" fill="#badfda" stroke="#527f80" stroke-width="1.2" />
{/snippet}

{#snippet mince()}
  {@const t=part(p,.035,.933)*10}
  {@const index=Math.min(9,Math.floor(t))}
  {@const batch=produce[index<4?0:1]}
  {@const f=t-index}
  {@const down=ease(f,.07,.50)-ease(f,.59,.9)}
  {@const edge=batch.x+batch.rx*(2*(index-batch.start+1)/batch.n-1)}
  {@const next=index===3?produce[1].x-produce[1].rx+2*produce[1].rx/6:edge+(index<9?2*batch.rx/batch.n:0)}
  {@render board()}
  <g transform="translate(64 56) rotate(-56) scale(.71)">{@render glove()}</g>
  <g transform="translate(50 55) rotate(-65) scale(.71)">{@render glove()}</g>
  {#each produce as s,g (s.x)}
    {@const count=Math.max(0,Math.min(s.n,Math.floor(t-s.start+.5)))}
    {@const face=-s.rx+count*2*s.rx/s.n}
    <defs><clipPath id="{id}-face-{g}"><rect x={face} y="-24" width={s.rx-face} height="50" /></clipPath></defs>
    {#each rows as y,row (y)}
      {@const cx=s.x-5*row}
      <g transform="translate({cx} {y})">
        {#if count<s.n}<g clip-path="url(#{id}-face-{g})">
          {#if g===0}<g transform="scale(.90)">{@render garlic()}</g>
          {:else}<g transform="scale(.81)">{@render bonnet()}{@render bonnetCap()}</g>{/if}
        </g>{/if}
        {#each cuts.slice(0,count) as c (c)}
          {@const mid=-s.rx+(c+.5)*2*s.rx/s.n}
          {@const scatter=ease(t-s.start-c,.5,.89)}
          {#each crumbs as b (b)}
            {@const x=mid-4*scatter+(b===1?1.9:-1.2)}
            {@const yy=(b-1)*(5+3*scatter)+(c%2?1.4:-1.4)*scatter}
            <path transform="translate({x} {yy}) rotate({(c*41+b*23)%74-37})" d={g?'M-2.6 -1.2 l3.6 -1.1 1.5 2.4 -3.2 1.7 -2 -.8Z':'M-2.7 -1.6 l3.3 -1.1 2.2 2.3 -2.9 2.2 -2.4 -.8Z'} fill={g?['#de4e28','#f07a39','#e96630'][b]:'#fff0c8'} stroke={g?'#9e462b':'#94734b'} stroke-width="1" />
          {/each}
        {/each}
      </g>
    {/each}
  {/each}
  {#if p<.975}<g opacity={1-ease(p,.928,.975)}><ChefKnife transform={`translate(${mix(edge,next,ease(f,.84,1))+2} ${122-26*(1-down)-20*ease(p,.928,.975)}) rotate(-90) scale(.95)`} /></g>{/if}
{/snippet}

{#snippet chip(i:number)}
  <path d="m-2.8 -1.4 3.8 -.8 1.9 1.9 -3.2 2 -2.4 -.8Z" fill={i%3?'#ed6332':'#ffa150'} stroke="#a44329" stroke-width=".75" />
{/snippet}

{#snippet marinate()}
  {@const toss=part(p,.48,.78)*2}
  {@const rock=Math.sin(2*Math.PI*toss)}
  {@const jump=Math.sin(Math.PI*(toss%1))**2}
  {@const coat=ease(p,.48,.73)}
  {@const tip=part(p,.01,.34)}
  {#if tip<1}<g transform={tipped(tip,chilliDish)} opacity={1-ease(tip,.8,1)}>{@render plate()}</g>{/if}
  <g transform="translate({156+8*rock} {130-5*jump}) rotate({6*rock}) scale(1.25 1)">{@render bowl()}</g>
  {#each shells as s,i (s)}
    <g transform="translate({156+(s[0]-146)*.88+8*rock+(i-3)*2.8*jump} {128+(s[1]-120)*.68-(26+4*(i%3))*jump+.09*(s[0]-146)*rock}) rotate({s[2]+18*rock}) scale(.63)">{@render shrimp(0,coat)}</g>
  {/each}
  {#each pepperChips as b (b.i)}
    {@const landX=155+56*b.x}
    {@const pos=transfer(tip,chilliDish,40*b.x,11*b.y,landX,127+10*b.y,b.i)}
    <g transform="translate({pos.x+8*rock} {pos.y-(27+b.i%4*3)*jump}) rotate({b.angle+pos.turn})">{@render chip(b.i)}</g>
  {/each}
  {#each spices as color,j (color)}
    {@const q=part(p,.05+j*.069,.34+j*.069)}
    {@const turn=ease(q,.12,.43)}
    {@const exit=ease(q,.76,1)}
    {@const x=spicesX[j]}
    {@const y=55+(j%2)*12}
    {#if exit<1}<g transform="translate({x+14*exit} {y-16*exit}) rotate({-43*turn}) scale(.76)" opacity={1-exit}>
      {@render spoon()}
      {#if q<.75}<path d="M-12 0 Q-8 -4 -5 -5 Q0 -11 5 -6 Q10 -4 12 -1 Q0 4 -12 0Z" transform="scale({1-ease(q,.32,.75)})" fill={color} stroke="#856345" stroke-width=".8" />{/if}
    </g>{/if}
    {#if q>.26 && coat<1}{#each granules as b (b.i)}
      {@const fall=part(q,.26+b.i*.018,.52+b.i*.018)}
      {#if fall>0}<circle cx={x-5+mix(b.x*3,(153-x)*.47+18*b.x,fall)+8*rock} cy={mix(y+2,126+8*b.y,fall*fall)-26*jump} r={1.42+.27*(b.i%2)} fill={color} stroke="none" opacity={1-coat} />{/if}
    {/each}{/if}
  {/each}
  {#if p>.77}<g opacity={ease(p,.77,.83)}>{@render timer('10 min',part(p,.78,.97))}</g>{/if}
{/snippet}

{#snippet measureOnion()}
  {@const change=.56}
  {@const move=ease(p,change,.68)}
  {@const tilt=19*move}
  {@const left=mix(13,17,move)}
  {@const top=mix(14,6,move)}
  {@const focus=ease(p,.86,.99)}
  <g transform="translate({left} {top}) scale(.76) rotate({tilt} 280 150)" opacity={1-ease(p,.83,.92)}>
    <!-- Keep the dicing scene mounted so its clip-path ID survives the loop. -->
    <g display={p < change ? undefined : 'none'}>
      <OnionPrep action="dice" progress={part(p,0,change)} />
    </g>
    {#if p>=change}{@render board()}{/if}
  </g>
  <g transform="translate({mix(244,154,focus)} {mix(148,115,focus)}) scale({1+1.05*focus}) translate(-244 -148)">
  <g transform="translate(244 148) scale(1.05)">{@render measuringCup(0)}</g>
  {#if p>=change}{#each onionBits as b,i (b)}
    {@const slide=ease(p,.60+.0013*i,.71+.0013*i)}
    {@const fall=part(p,.71+.0013*i,.81+.0013*i)}
    {@const dx=mix(b.x,280,slide)-280}
    {@const dy=mix(b.y,150,slide)-150}
    {@const rad=tilt*Math.PI/180}
    {@const x=left+.76*(280+dx*Math.cos(rad)-dy*Math.sin(rad))}
    {@const y=top+.76*(150+dx*Math.sin(rad)+dy*Math.cos(rad))}
    <g transform="translate({mix(x,244+(i%7-3)*4.5,fall)} {mix(y,168-Math.floor(i/7)*1.8,fall*fall)}) rotate({b.a+tilt}) scale({mix(.76,.49,fall)})">{@render onionDie()}</g>
  {/each}{/if}
  <path d="M252 157.5 h9" fill="none" stroke="#4e6769" stroke-width="1.5" />
  <text x="272" y="162" stroke="none" fill="#ece3c8" font-family="sans-serif" font-size="12" font-weight="bold">¼</text>
  </g>
{/snippet}

{#if step===1}{@render mince()}{:else if step===2}{@render marinate()}{:else if step===3}{@render measureOnion()}{/if}
