<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PacketPrep from './DrunkenNoodlesPadKeeMaoPrep.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { board, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { cod } from './FishInGreekStyleFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap, drips } from './KoshariFood.svelte';
  import { pot, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { bubbling } from './ThaiCurryNoodleSoupFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pakLeaf, noodles, sides } from './ThaiStyleFishBrothWithGreensFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const leaves=Array.from({length:8},(_,i)=>({i,head:Math.floor(i/4),n:i%4,s:[.84,.93,.97,1.02][i%4]}));
  const edges=[-77,-36,0,36,77];
  // Heights of the fillet where the three crosscuts expose fresh flesh.
  const cutTops=[-14,-21,-20];
  const cutBottoms=[12,18,18];
  const columns=[0,1,2,3];
  function leafPose(i:number,t:number) {
    const {head,n}=leaves[i], move=ease(t,.28,.75), arc=Math.sin(Math.PI*move);
    const angle=mix([-40,37,-16,11][n],[-7,-1,1,8][n],move);
    const x=mix(head?222:97,49+32*i,move), y=mix(133+2*(n%2),148-6*(n%2),move)-18*arc;
    return {x,y,angle,gx:x+Math.sin(angle*Math.PI/180)*11,gy:y-Math.cos(angle*Math.PI/180)*11};
  }
</script>

{#snippet separate()}
  {@const time=8*part(p,.035,.94)}
  {@const k=Math.min(7,Math.floor(time))}
  {@const t=time-k}
  {@const pose=leafPose(k,t)}
  {@const last=leafPose(Math.max(0,k-1),1)}
  {@const approach=ease(t,0,.20)}
  {@const release=ease(t,.76,.98)}
  <g transform="translate(0 -38) scale(1 1.25)">{@render board()}</g>
  {#each leaves as l (l.i)}
    {@const pose=leafPose(l.i,time-l.i)}
    <g transform="translate({pose.x} {pose.y}) rotate({pose.angle}) scale({l.s})">{@render pakLeaf(l.n)}</g>
  {/each}
  {#if p<.99}
    {@const exit=ease(p,.94,.99)}
    {@const gx=mix(k?last.gx:pose.gx+21,pose.gx,approach)}
    {@const gy=mix(k?last.gy-22:pose.gy-33,pose.gy,approach)-22*release}
    <g transform="translate({gx+18*exit} {gy-23*exit}) rotate(-17) scale(.64)" opacity={1-exit}>{@render tongs(1-ease(t,.18,.28)+ease(t,.75,.83))}</g>
  {/if}
{/snippet}

{#snippet waterPot(amount:number)}
  {@render pot('#897d70')}
  {#if amount>0}
    <g transform="translate(160 {110+3*(1-amount)}) scale({Math.sqrt(amount)})">
      <ellipse rx="77.3" ry="19.4" fill="#91bec2" stroke="none"/>
      <path d="M-61 -3 q9 -6 22 -6 M32 12 q13 -1 20 -4" stroke="#d7edef" fill="none" stroke-width="1.7"/>
    </g>
  {/if}
{/snippet}

{#snippet cookNoodles()}
  {@const deposit=ease(p,.12,.43)}
  {@const soft=ease(p,.34,.92)}
  {@render burner(160,182,.76)}{@render waterPot(1)}
  {#each sides as s (s)}
    <g transform="translate({160+s*mix(11,28,soft)} {mix(53+s*4,110+s*1.5,deposit)}) rotate({mix(-24,s*6,soft)}) scale({mix(1.18,.92,soft)} {mix(.79,.76,soft)})">{@render noodles(soft)}</g>
  {/each}
  {#if deposit>0}<ellipse cx="160" cy="110" rx="77.3" ry="19.4" fill="#95c5cb" stroke="none" opacity={.22*deposit}/>{/if}
  {@render bubbling(p*4,.42,.8)}
  <g opacity=".72">{@render steam(200,88,p)}</g>
  <!-- Use the existing packet with its pictorial directions rather than inventing a cook time. -->
  <svg x="25" y="22" width="59" height="84" viewBox="31 35 66 94" overflow="hidden"><PacketPrep step={1} progress={0}/></svg>
  {#if p<.46}
    {@const lift=ease(p,.37,.46)}
    <g transform="translate({165+25*lift} {mix(49,104,deposit)-39*lift}) rotate(6) scale(.74)" opacity={1-lift}>{@render tongs(ease(p,.34,.39))}</g>
  {/if}
{/snippet}

{#snippet rinse()}
  {@const reframe=ease(p,.015,.19)}
  {@const load=part(p,.20,.53)}
  {@const rim=mix(78,43,reframe)}
  {@const lipX=mix(238,140,reframe)}
  {@const lipY=mix(110,60,reframe)}
  {@const pour=ease(load,.03,.24)}
  {@const leave=ease(load,.81,1)}
  {@const flow=ease(p,.49,.59)-ease(p,.74,.81)}
  {@const shake=4*Math.sin(part(p,.78,.96)*6*Math.PI)*(ease(p,.77,.82)-ease(p,.93,.97))}
  {@const x=175+shake}
  <g opacity={reframe}>{@render basin()}{@render tap(181,24,76,flow)}</g>
  {#if reframe<1}<g opacity={1-reframe}>{@render burner(160,182,.76*(1-reframe))}</g>{/if}
  <g opacity={reframe} transform="translate({x} 112) scale(1.22 .91)">{@render colander()}</g>
  {#if load<1}
    <g transform="translate({lipX-25*leave} {lipY-4*leave}) rotate({35*pour}) translate({-rim} 0) scale({rim/78}) translate(-160 -110)" opacity={1-leave}>{@render waterPot(1-ease(load,.16,.68))}</g>
    {@render jet(load,.18,.63,lipX,lipY,161,111,'#97c6ca',5.8)}
  {/if}
  {#each sides as s,j (s)}
    {@const f=ease(load,.24+.36*j,.43+.36*j)}
    <g transform="{feedPose(load,lipX,lipY,rim,s*28/(78*.76),s*1.5/(78*.22),j,x+24*s,112+1.5*s)} rotate({s*6+28*pour*(1-f)}) scale({mix(.92*rim/78,.83,f)} {mix(.76*rim/78,.76,f)})">{@render noodles()}</g>
  {/each}
  {#if flow>0}<path d="M176 111l-5 -4 m10 3 3 -6 m0 6 6 -2" fill="none" stroke="#d7ece6" stroke-width="2" opacity={flow}/>{/if}
  {@render drips(x,150,p,ease(load,.26,.56)-ease(p,.81,.975))}
{/snippet}

{#snippet dice()}
  {@const seam=ease(p,.075,.29)}
  {@const rowGap=ease(p,.29,.36)}
  {@const time=3*part(p,.39,.91)}
  {@const k=Math.min(2,Math.floor(time))}
  {@const f=time-k}
  {@const cut=part(f,.10,.65)}
  {@render board()}
  <g transform="translate(166 119) scale(1.19)">
    <defs><g id="{id}-fillet">{@render cod()}</g></defs>
    {#each [0,1] as r (r)}
      {@const y0=r?-1:-27}
      {@const contact=r?.61:.35}
      {#each columns as c (c)}
        {@const lo=edges[c]}
        {@const hi=edges[c+1]}
        {@const at=Math.min(c,2)+contact}
        {@const freed=ease(time,at,at+.24)}
        {@const depth=5*freed}
        <clipPath id="{id}-cut-{r}-{c}"><rect x={lo} y={y0} width={hi-lo} height="26"/></clipPath>
        <g transform="translate({(c-1.6)*7*freed} {(r?4:-4)*rowGap+(r?3:-3)*freed})">
          {#if !r && rowGap>0}
            {@const left=Math.max(lo,-72)}
            {@const right=Math.min(hi,73)}
            <path d="M{left} -1 H{right} l{2*rowGap} {5*rowGap} H{left+2*rowGap}Z" fill="#c6bdab" stroke="#958d7d" stroke-width={rowGap}/>
          {/if}
          {#if c<3 && freed>0}
            {@const top=r?-1:cutTops[c]}
            {@const bottom=r?cutBottoms[c]:-1}
            <path d="M{hi} {top} l{2*freed} {depth} v{bottom-top} l{-2*freed} {-depth}Z" fill="#d9cfba" stroke="#958d7d" stroke-width={freed}/>
          {/if}
          <use href="#{id}-fillet" clip-path="url(#{id}-cut-{r}-{c})"/>
        </g>
      {/each}
    {/each}
    {#if p<.37}
      {@const down=ease(p,0,.075)-ease(p,.30,.37)}
      <g opacity={1-ease(p,.32,.37)}><ChefKnife transform="translate({mix(-73,74,seam)} {-1-26*(1-down)}) scale(-.44 .44) translate(48 22)"/></g>
    {:else if p<.99}
      {@const y=mix(-30,30,cut)-60*ease(f,.70,.90)}
      {@const x=mix(edges[k+1],edges[Math.min(k+2,3)],ease(f,.91,1))}
      <g opacity={ease(p,.37,.39)-ease(p,.92,.99)}><ChefKnife transform="translate({x} {y}) rotate(-90) scale(.47) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render separate()}
{:else if step===2}{@render cookNoodles()}
{:else if step===3}{@render rinse()}
{:else if step===6}{@render dice()}{/if}
