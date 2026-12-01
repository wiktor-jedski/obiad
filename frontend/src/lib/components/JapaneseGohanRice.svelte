<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, sieve, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { grain, paddle, defs } from './SushiFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { waterMeasure } from './SquashLinguineFood.svelte';
  import { counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=Array.from({length:88},(_,i)=>{
    const r=Math.sqrt((i+.5)/88), a=i*2.39996;
    return {i,x:r*Math.cos(a),y:r*Math.sin(a),angle:i*47%160-80,delay:(i*17%19)*.020};
  });
  const portions=[[-31,0,23,11],[24,-2,25,12],[-4,3,29,15]];
  const clearWater='#9acbd3';
</script>

{#snippet kernel(x:number,y:number,a:number,size=1)}
  <use href="#{id}-grain" transform="translate({x} {y}) rotate({a}) scale({size})"/>
{/snippet}
{#snippet rawRice(rx:number,ry:number,rub=0,motion=0)}
  {#each grains as g (g.i)}
    {@const theta=motion*(.30+g.y*.13)}
    {@const scuff=rub*Math.sin(g.i*1.7+theta*6)}
    {@render kernel(rx*(g.x*Math.cos(theta)-g.y*Math.sin(theta))+scuff*2,ry*(g.y*Math.cos(theta)+g.x*Math.sin(theta))+scuff,g.angle+motion*21+scuff*13)}
  {/each}
{/snippet}
<!-- Slide to the lip in the coordinate system of the tipped vessel, then fall under gravity. -->
{#snippet transfer(t:number,sx:number,sy:number,degrees:number,reach:number,rx:number,ry:number,tx:number,ty:number,endRx:number,endRy:number)}
  {@const a=degrees*Math.PI/180}
  {#each grains as g (g.i)}
    {@const slide=ease(t,g.delay,g.delay+.28)}
    {@const drop=part(t,g.delay+.28,g.delay+.64)}
    {@const dx=(-reach+g.x*rx)*(1-slide)}
    {@const dy=g.y*ry*(1-slide)}
    {@render kernel(mix(sx+dx*Math.cos(a)-dy*Math.sin(a),tx+g.x*endRx,drop),mix(sy+dx*Math.sin(a)+dy*Math.cos(a),ty+g.y*endRy,drop*drop),g.angle+degrees*(1-drop))}
  {/each}
{/snippet}
{#snippet water(level:number,milk:number)}
  {#if level>0}
    {@const w=Math.sqrt(level)}
    <ellipse rx={73*w} ry={17*w} fill={clearWater} opacity=".55" stroke="none"/>
    <ellipse rx={73*w} ry={17*w} fill="#ecede0" stroke="none" opacity={milk*.77}/>
    <path d="M{-63*w} 0 q{13*w} {-8*w} {32*w} {-9*w} m{65*w} {16*w} q{16*w} -1 {24*w} -5" fill="none" stroke="#e1efed" stroke-width="1.6" opacity={w}/>
  {/if}
{/snippet}
{#snippet wash()}
  {@const fill=ease(p,.08,.33)}
  {@const rub=ease(p,.32,.43)-ease(p,.79,.94)}
  {@const motion=rub*Math.sin(6*Math.PI*part(p,.32,.94))}
  {@const cloudy=ease(p,.35,.87)}
  {@render basin()}
  <g transform="translate(154 114) scale(1.16 1.24)">{@render bowl()}</g>
  <g transform="translate(154 114)">
    {@render rawRice(54,12,rub,motion)}
    {@render water(fill,cloudy)}
    <g transform="scale(1 .26)" opacity={rub*.76} fill="none" stroke="#f1f3df" stroke-width="4">
      <g transform="rotate({motion*18})"><path d="M-48 8 Q-58 -28 -15 -35 Q6 -39 15 -32 M46 -6 Q50 23 22 30 Q1 36 -11 31"/></g>
    </g>
  </g>
  {@render shower(164,38,61,ease(p,.015,.08)-ease(p,.29,.35))}
{/snippet}
{#snippet rinse()}
  {@const move=ease(p,.01,.16)}
  {@const pour=part(p,.135,.36)}
  {@const tip=27*ease(p,.09,.19)}
  {@const sx=mix(236,161,move)}
  {@const sy=mix(114,92,move)}
  {@const rinses=6*part(p,.365,.90)}
  {@const count=Math.min(5,Math.floor(rinses))}
  {@const beat=rinses-count}
  {@const flow=ease(beat,.035,.16)-ease(beat,.66,.83)}
  {@const sway=4*Math.sin(beat*Math.PI*2)*flow}
  {@const x=164+sway}
  {@const y=113+45*(1-move)}
  {@const milky=(1-(count+beat)/6)**1.35}
  {@const draining=ease(p,.15,.19)-ease(p,.29,.36)+flow*.85}
  {@const drops=ease(p,.16,.22)-ease(p,.90,.97)}
  {@render basin()}
  {@render shower(164,38,61,flow)}
  <g opacity={Math.max(draining,drops*.75)} stroke-linecap="round">
    {#each [-19,-7,7,20] as dx,i (dx)}
      {@const f=(p*13+i*.27)%1}
      <path d="M{x+dx} {y+27} l{dx*.12} {17+6*Math.cos(i)}" fill="none" stroke={clearWater} stroke-width={3.5*draining}/>
      <path d="M{x+dx} {y+27} l{dx*.12} {17+6*Math.cos(i)}" fill="none" stroke="#e7e8d8" stroke-width={3.7*draining} opacity={milky}/>
      <ellipse cx={x+dx} cy={y+29+23*f} rx="1.5" ry="2.5" fill={milky>.5?'#dce4db':clearWater} stroke="none" opacity={1-f}/>
    {/each}
  </g>
  <g transform="translate({x} {y}) scale(-.90 .89)" opacity={move}>{@render sieve()}</g>
  {#if p<.365}
    <g transform="translate({sx} {sy}) rotate({tip}) translate(-82 0)" opacity={1-ease(p,.32,.365)}>
      <g transform="scale(1.16 1.24)">{@render bowl()}</g>
    </g>
    {@render stream(sx,sy,x,y,'#e1e4d7',6,ease(p,.13,.16)-ease(p,.27,.32))}
  {/if}
  {@render transfer(pour,sx,sy,tip,82,54,12,x,y,44,7.2)}
  {#if p<.365}
    <g transform="translate({sx} {sy}) rotate({tip}) translate({-82+50*pour} 0) scale({1-pour})" opacity={1-ease(p,.32,.365)}>{@render water(1,1)}</g>
  {/if}
{/snippet}

{#snippet clump(w:number,h:number)}
  <path d="M{-w} 1 Q{-w-1} {-h*.34} {-w*.76} {-h*.45} Q{-w*.61} {-h*.91} {-w*.31} {-h*.86} Q{-w*.08} {-h*1.26} {w*.16} {-h*.98} Q{w*.48} {-h*1.04} {w*.63} {-h*.65} Q{w*.95} {-h*.68} {w} 0 Q{w*.92} {h*.45} {w*.39} {h*.46} Q0 {h*.70} {-w*.46} {h*.47} Q{-w*.87} {h*.48} {-w} 1Z" fill="url(#{id}-rice)" stroke="#c2b9a0" stroke-width="1.1"/>
{/snippet}
{#snippet portionsInPot(fluff=0,fold=0,consumed=0)}
  <g><ellipse rx={56-7*consumed/3} ry="10" fill="url(#{id}-rice)" stroke="#c3b9a0" stroke-width="1"/>
    {#each portions as pos,i (pos)}
      {@const left=1-ease(consumed,i,i+1)}
      {@const lift=Math.sin(part(fold-i,.31,.80)*Math.PI)}
      {#if left>0}<g transform="translate({pos[0]+5*lift} {pos[1]-10*lift}) scale({Math.sqrt(left)})">{@render clump(pos[2],pos[3]*(.55+fluff*.45))}</g>{/if}
    {/each}
  </g>
{/snippet}
{#snippet lid(up:number,fog:number,vent:number)}
  {#if up<1}
    <g transform="translate({24*up} {-83*up}) rotate({11*up}) scale(.688 .65)" opacity={1-ease(up,.62,1)}>
      <g transform="translate(-146 -120)">{@render cover(0,fog)}</g>
      <ellipse cx="51" cy="-16" rx="4.7" ry="3.4" fill="#526368" stroke="#c4d2cc" stroke-width="1.8"/>
      <g transform="translate(51 -18)" opacity={vent} fill="none" stroke="#e5e9dd" stroke-width="2.9">
        <path d="M0 0 q{6*Math.cos(p*15)} -9 0 -18 t2 -19"/><path d="M4 -9 q10 -11 4 -19" opacity=".46"/>
      </g>
    </g>
  {/if}
{/snippet}
{#snippet liquid(amount:number,hot:number)}
  {#if amount>0}
    <ellipse rx={59*Math.sqrt(amount)} ry={14*Math.sqrt(amount)} opacity=".70" fill="#a5ccd0" stroke="none"/>
    {@render bubbles(p,0,0,49,10,hot)}
    <g fill="none" stroke="#f2f4e3" stroke-width="2.1" opacity={hot}>
      {#each [-32,-13,4,22,38] as dx,i (dx)}
        {@const f=(p*6+i*.29)%1}
        <ellipse cx={dx} cy={Math.sin(i*3.4)*7} rx={2+f*4} ry={1+f*2.7} opacity={1-f*.78}/>
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet boil()}
  {@const tilt=ease(p,.015,.10)}
  {@const tipped=27*tilt}
  {@const lipY=66+20*tilt}
  {@const pour=part(p,.08,.36)}
  {@const waterIn=ease(p,.44,.67)}
  {@const hot=ease(p,.68,.94)}
  {@render counterBase(0,ease(p,.54,.75))}
  <g transform="translate(146 115)">{@render saucepan(id,0,'')}</g>
  {#if p<.43}<g transform="translate(147 {lipY}) rotate({tipped}) translate(-47 0) scale(-.78 .82)" opacity={1-ease(p,.35,.43)}>{@render sieve()}</g>{/if}
  {@render transfer(pour,147,lipY,tipped,47,37,6,146,115,53,11)}
  <g transform="translate(146 115)">{@render liquid(waterIn,hot)}</g>
  {#if p>.30 && p<.75}
    {@const tip=ease(p,.37,.45)-ease(p,.67,.73)}
    <g transform="translate(173 57) rotate({-69*tip}) scale(.87) translate(27 25)" opacity={ease(p,.30,.37)-ease(p,.68,.75)}>{@render waterMeasure(1-waterIn,1-ease(p,.375,.435))}</g>
    {@render stream(173,57,164,115,clearWater,5.4,ease(p,.435,.46)-ease(p,.64,.68))}
  {/if}
  <g opacity={hot}>{@render steam(141,96,p)}</g>
{/snippet}
{#snippet simmer()}
  {@const low=ease(p,.025,.25)}
  {@const close=ease(p,.22,.46)}
  {@const cook=ease(p,.45,.95)}
  {@render counterBase(0,1-.67*low)}
  <g transform="translate(146 115)">
    {@render saucepan(id,0,'')}
    {#if cook<1}<g opacity={1-cook}>{@render rawRice(53,11)}</g>{/if}
    <g opacity={cook}>{@render portionsInPot()}</g>
    {@render liquid(1-cook,(1-.70*low)*(1-cook))}
    <g opacity={(1-close)*(.6+.4*(1-low))}>{@render steam(-5,-19,p)}</g>
    {@render lid(1-close,cook,close)}
  </g>
  <g opacity={close}>{@render timer('15 min',part(p,.46,.96))}</g>
{/snippet}
{#snippet rest()}
  {@const move=ease(p,.05,.43)}
  {@const elapsed=part(p,.43,.96)}
  {@render counterBase(move,.33*(1-ease(p,.02,.13)))}
  <g transform={panToCounter(move)}><g transform="translate({146+146*move} {115-16*Math.sin(move*Math.PI)})">
    {@render saucepan(id,0,'')}{@render portionsInPot()}{@render lid(0,1-.24*elapsed,.87-.77*elapsed)}
  </g></g>
  <g opacity={ease(p,.36,.48)}>{@render timer('15 min',elapsed)}</g>
{/snippet}
{#snippet panRest()}
  <!-- Crop the shared counter to its trivet, undoing the camera zoom for the pan close-ups. -->
  <svg x="-65" y="44" width="130" height="39" viewBox="133.4 150 100 30" overflow="hidden">
    {@render counterBase(1,0)}
  </svg>
{/snippet}
{#snippet fluff()}
  {@const zoom=ease(p,.02,.23)}
  {@const open=ease(p,.04,.24)}
  {@const poured=ease(p,.30,.45)}
  {@const fold=3*part(p,.45,.94)}
  {@const i=Math.min(2,Math.floor(fold))}
  {@const beat=fold-i}
  {@const reach=ease(beat,.02,.30)-ease(beat,.78,1)}
  {@const lift=Math.sin(Math.PI*part(beat,.31,.80))}
  {@const paddleX=mix(portions[i][0]-9+13*ease(beat,.31,.80),portions[Math.min(i+1,2)][0]-9,ease(beat,.80,1))}
  <g transform="translate({mix(183.42,149,zoom)} {mix(116.15,117,zoom)}) scale({mix(.77,1.08,zoom)})">
    {@render panRest()}
    {@render saucepan(id,0,'')}
    {@render portionsInPot(fold/3,fold)}
    <g opacity={poured*(1-ease(p,.45,.86))} fill="#d5b77b" stroke="none"><ellipse cx="-2" cy="-3" rx={17*poured} ry="3.8"/><ellipse cx="13" cy="2" rx={9*poured} ry="2.5"/></g>
    {@render lid(open,.76,.10*(1-open))}
    <g opacity={.57*open}>{@render steam(-13,-20,p)}</g>
    {#if p>.19 && p<.49}
      {@const tip=ease(p,.25,.32)}
      <g opacity={ease(p,.19,.25)-ease(p,.44,.49)} transform="translate(-2 -37) rotate({-32*tip}) scale(.87)">
        {@render spoon()}<ellipse rx={12*(1-poured)} ry={5*(1-poured)} fill="#d7b87e" stroke="none" transform="rotate(-20)"/>
      </g>
      {@render stream(-9,-31,-3,-5,'#e1c489',3.3,ease(p,.295,.32)-ease(p,.415,.45))}
    {/if}
    {#if p>.44 && p<.98}
      <g transform="translate({paddleX} {-20+21*reach-11*lift}) rotate({24+37*lift}) scale(.82)" opacity={ease(p,.44,.48)-ease(p,.92,.98)}>{@render paddle()}</g>
    {/if}
  </g>
{/snippet}
{#snippet serve()}
  {@const scoops=3*part(p,.025,.94)}
  {@const n=Math.min(2,Math.floor(scoops))}
  {@const beat=scoops-n}
  {@const load=ease(beat,.09,.23)}
  {@const travel=ease(beat,.23,.61)}
  {@const tip=ease(beat,.60,.77)}
  {@const deposit=ease(beat,.65,.82)}
  {@const returnTo=ease(beat,.82,1)}
  {@const startX=78+portions[n][0]*.78}
  {@const endX=208+(n===0?-20:n===1?18:0)}
  {@const nextX=78+portions[(n+1)%3][0]*.78}
  {@const x=mix(mix(startX,endX,travel),nextX,returnTo)}
  {@const y=mix(mix(77,114-4*n,travel)-25*Math.sin(travel*Math.PI),77,returnTo)-18*Math.sin(returnTo*Math.PI)-11*(1-load)*(n===0?1:0)}
  <g transform="translate(78 78) scale(.78)">{@render panRest()}{@render saucepan(id,0,'')}{@render portionsInPot(1,0,n+load)}</g>
  <g transform="translate(208 137) scale(1.05 1.03)">{@render bowl()}</g>
  {#each portions as pos,i (pos)}
    {@const t=i<n?1:i===n?deposit:0}
    {#if t>0}<g transform="translate({208+(i===0?-20:i===1?18:0)} {mix(116-4*i,134-i*4,t)}) scale({Math.sqrt(t)})">{@render clump(i===2?39:28,14+i*2)}</g>{/if}
  {/each}
  {#if p<.96}
    <g transform="translate({x} {y}) rotate({27+40*travel+34*tip-74*returnTo})" opacity={1-ease(p,.90,.96)}>
      <g transform="scale(.85)">{@render paddle()}</g>
      {#if load>0 && deposit<1}<g transform="translate(0 -2) rotate({-25-37*travel}) scale({Math.sqrt(load*(1-deposit))*.77})">{@render clump(22,12)}</g>{/if}
    </g>
  {/if}
  <g opacity={ease(scoops,.69,1)}>{@render steam(209,103,p)}</g>
{/snippet}
{#snippet chill()}
  {@const move=ease(p,.56,.92)}
  {@const tool=part(p,.06,.52)}
  {@const stroke=Math.min(1,Math.floor(2*tool))}
  {@const beat=2*tool-stroke}
  {@const left=ease(tool,.06,.325)}
  {@const right=ease(tool,.56,.825)}
  {@const flatten=(left+right)/2}
  {@const paddleX=stroke===0?-83*left*(1-ease(beat,.77,1)):83*right}
  <g transform="translate({300*(1-ease(p,.46,.65))} 0)">{@render fridge()}</g>
  <g transform="translate({mix(151,215,move)} {mix(119,126,move)-14*Math.sin(Math.PI*move)}) scale({mix(.96,.38,move)})">
    <g transform="translate(-157 -113)">{@render tray()}</g>
    <g transform="translate({31*(right-left)} {-2-3*flatten})">{@render clump(33+62*flatten,26-13*flatten)}</g>
    {#each grains as g (g.i)}
      {@const spread=g.x<0?left:right}
      {@render kernel(g.x*(29+61*spread),-4+g.y*(7+11*spread)-(1-spread)*12*(1-Math.abs(g.x)),g.angle+spread*22,1.1)}
    {/each}
    {#if p<.55}<g transform="translate({paddleX} {-21+16*(ease(beat,.015,.12)-ease(beat,.65,.82))}) rotate({mix(-39,39,ease(tool,.38,.50))}) scale(.85)" opacity={ease(p,.01,.065)-ease(p,.50,.55)}>{@render paddle()}</g>{/if}
    <g opacity={1-flatten}>{@render steam(2,-32,p)}</g>
  </g>
{/snippet}

<g stroke="#48514c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render defs(id)}<defs><g id="{id}-grain">{@render grain()}</g></defs>
  {#if step===1}{@render wash()}
  {:else if step===2}{@render rinse()}
  {:else if step===3}{@render boil()}
  {:else if step===4}{@render simmer()}
  {:else if step===5}{@render rest()}
  {:else if step===6}{@render fluff()}
  {:else if step===7}{@render serve()}
  {:else if step===8}{@render chill()}{/if}
</g>
