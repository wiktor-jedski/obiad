<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { board, bowl, sieve, zucchini, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { whole, shower, towel } from './RatatouilleFood.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  import { drained, halfMoon, morsel } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const mushroomEdges = [-32, -14, 0, 14, 32];
  const mushroomCutX = (cut: number) => (cut < 3 ? 110 : 214) + mushroomEdges[cut % 3 + 1];
  const garlicEdges = [-24, -13, -4, 5, 14, 24];
  const zEdges = [7, 18, 30, 42, 54, 66, 78, 89];
  const scallionEdges = [70, 87, 100, 113, 126, 139, 152, 165, 178, 191, 204, 217, 230, 246];
  const bulbSkin = [
    'M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z',
    'M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'
  ];
  const stalkRows = [102, 122, 142];
</script>

{#snippet mushrooms()}
  {@const wipe=ease(p,.045,.18)}
  {@const turn=ease(p,.31,.48)}
  {@const cuts=6*part(p,.49,.96)}
  {@const cut=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-cut}
  {@const done=cut+Number(f>=.52)}
  {@render board()}
  <defs>
    <g id="{id}-button">
      <path d="M-11 13 Q-10 21 -13 26 Q-7 32 6 29 L12 26 L9 12Z" fill="#f3e7d2"/>
      <path d="M-5 20 l-1 6 m9 -6 l1 5" stroke="#c6ac8b" fill="none" stroke-width="1.5"/>
      <path d="M-36 3 C-36 -14 -19 -28 0 -28 C20 -28 35 -15 36 3 Q34 19 3 21 Q-29 21 -36 3Z" fill="#d2b18e"/>
      <path d="M-35 3 Q-21 17 2 15 Q26 14 35 2 Q33 20 2 20 Q-26 20 -35 7Z" fill="#ad8b70" stroke="none"/>
      <path d="M-27 -6 q6 -12 18 -15" fill="none" stroke="#f4ddbb" stroke-width="2.8"/>
      <path d="m-20 -9 3 -2 2 2 -3 2Z m22 -10 3 1 -2 2Z m13 12 3 1 -2 2Z" fill="#876a4a" stroke="none" opacity={1-wipe}/>
    </g>
  </defs>
  {#each [-1,1] as side,h (side)}
    {@const count=Math.max(0,Math.min(3,done-h*3))}
    <defs>
      <clipPath id="{id}-cap{h}"><rect x={h?0:-40} y="-34" width="40" height="70"/></clipPath>
      <g id="{id}-laid{h}" transform="rotate({-side*90*turn})"><use href="#{id}-button" clip-path="url(#{id}-cap{h})"/></g>
    </defs>
    <g transform="translate({mix(160,h?214:110,turn)} {mix(118,134,turn)})">
      {#if count<3}
        <clipPath id="{id}-remaining{h}"><rect x={count?mushroomEdges[count]:-42} y="-42" width="85" height="84"/></clipPath>
        <use href="#{id}-laid{h}" clip-path="url(#{id}-remaining{h})"/>
      {/if}
      {#each mushroomEdges.slice(1) as end,j (end)}
        {#if j<count || count===3}
          {@const fan=ease(cuts-h*3-Math.min(j,2),.52,.94)}
          {@const mid=(end+mushroomEdges[j])/2}
          <g transform="translate({(j-2)*9*fan} {(j%2?3:-2)*fan})">
            <clipPath id="{id}-slice{h}-{j}"><rect x={mushroomEdges[j]} y="-42" width={end-mushroomEdges[j]} height="84"/></clipPath>
            <use href="#{id}-laid{h}" clip-path="url(#{id}-slice{h}-{j})" opacity={1-fan}/>
            <g transform="translate({mid} -12) rotate({(h?1:-1)*10*fan}) scale({1.55*fan} 1.65)" opacity={fan}>
              {#if j===1 || j===2}
                {@render morsel('mushroom',h,0)}
              {:else}
                <path d="M-7 2 Q-6 -9 3 -10 Q8 -8 8 -1 Q4 4 -7 2Z" fill="#f3e4ca" stroke="#a28568" stroke-width="1.2"/>
                <path d="M-6 1 Q1 3 7 -2" fill="none" stroke="#b48f74" stroke-width="1.5"/>
              {/if}
            </g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.22}
    {@const dip=ease(p,0,.045)-ease(p,.18,.22)}
    <g transform="translate({129+56*wipe} {64+38*dip}) rotate(-9) scale(.67)" opacity={1-ease(p,.18,.22)}>{@render towel(wipe*.55)}</g>
  {:else}
    {@const opening=p<.49}
    {@const down=opening?ease(p,.23,.31)-ease(p,.32,.4):ease(f,.04,.52)-ease(f,.59,.85)}
    {@const x=opening?mix(160,mushroomCutX(0),ease(p,.39,.48)):mix(mushroomCutX(cut),mushroomCutX(Math.min(cut+1,5)),ease(f,.85,1))}
    <g opacity={ease(p,.22,.235)-ease(p,.96,.995)}><ChefKnife transform="translate({x} {80+(opening?68:56)*down}) rotate({-36-69*down}) scale(.72) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const peel = part(p,.23,.38)}
  {@const chop = part(p,.73,.96)*4}
  {@const k = Math.min(3,Math.floor(chop))}
  {@const f = chop-k}
  {@const done = k+Number(f>=.52)}
  {@render board()}
  {#if p <= .25}
    {@render peeledOnion()}
    <g opacity={1-ease(p,.215,.25)}><OnionPrep action="peel" progress={.955*part(p,0,.215)} /></g>
  {:else if p < .38}
    {@render peeledOnion()}
  {:else if p < .73}
    <OnionPrep action="dice" progress={part(p,.38,.72)} />
  {:else}
    <mask id="{id}-dice"><rect x="95" y="112" width="88" height="48" fill="white" stroke="none" /></mask>
    <g mask="url(#{id}-dice)"><OnionPrep action="dice" progress={1} /></g>
  {/if}
  <g transform="translate(73 128) scale(.8)">
    {#if done < 4}
      <clipPath id="{id}-clove"><rect x={garlicEdges[done]} y="-35" width="54" height="57" /></clipPath>
      <g clip-path="url(#{id}-clove)">{@render whole('garlic')}</g>
    {/if}
    {#if p<.44}
      {#each bulbSkin as d,i (d)}
        {@const slip=ease(peel,.04+i*.28,.68+i*.27)}
        <g transform="translate({(i?17:-17)*slip} {-30*slip}) rotate({(i?51:-43)*slip}) scale(1 {1-.38*slip})" opacity={1-ease(p,.38,.44)}>
          <path {d} fill={i?'#ddc1ab':'#c3a08c'} stroke="#aa8977" stroke-width="1.3" />
          <path d={i?'M-2 -24 Q15 -10 12 3':'M-9 -16 Q-22 -1 -14 10'} stroke="#f1d8be" fill="none" />
        </g>
      {/each}
      {#if peel>0 && peel<1}<ChefKnife transform="translate({-12+29*peel} {-5-29*peel}) rotate(-39) scale(.52) translate(48 22)" />{/if}
    {/if}
    {#each garlicEdges.slice(1) as end,i (end)}
      {#if i<done || done===4}
        {@const split=ease(chop-Math.min(i,3),.52,.88)}
        {#each [0,1,2,3] as j (j)}
          <g transform="translate({end-5+(j%2-1)*5+(i-3)*2.6*split} {-7+Math.floor(j/2)*10+(j%2?4:-2)*split}) rotate({j*24}) scale(1.25)">{@render morsel('garlic',j)}</g>
        {/each}
      {/if}
    {/each}
    {#if p>=.73 && p<.995}
      {@const press=ease(f,.04,.52)-ease(f,.59,.84)}
      <g opacity={ease(p,.73,.747)-ease(p,.96,.995)}><ChefKnife transform="translate({mix(garlicEdges[k+1],garlicEdges[Math.min(4,k+2)],ease(f,.84,1))} {-37+53*press}) rotate(-104) scale(.58) translate(48 22)" /></g>
    {/if}
  </g>
{/snippet}

{#snippet chickpeas()}
  {@const tipped=ease(p,.035,.23)-ease(p,.59,.78)}
  {@const pourY=45+20*tipped}
  {@const stream=ease(p,.18,.27)-ease(p,.56,.66)}
  {@const raise=ease(p,.62,.9)}
  {@const lipY=101-12*raise}
  <g transform="translate(151 143) scale(.98 .83)">
    {@render bowl()}
    <ellipse rx={57*ease(p,.29,.71)} ry={10*ease(p,.29,.71)} cy="2" fill="#bb9a65" stroke="none" />
  </g>
  {#each [-14,-4,9,16] as dx,i (dx)}
    {@const running=ease(p,.24,.31)-ease(p,.65+.026*i,.77+.026*i)}
    {@const fall=(p*6+i*.29)%1}
    <path d="M{151+dx} {lipY+29+fall*13} q-1 4 0 {4*running}" fill="none" stroke="#c6b184" opacity={running} stroke-width="2.3" />
  {/each}
  <g transform="translate(151 {lipY}) scale(1 .82)">{@render sieve()}</g>
  {#if stream>0}<path d="M126 {pourY} Q124 78 136 {lipY}" fill="none" stroke="#c9ae76" stroke-width={5.5*stream} />{/if}
  {#each drained as s (s.i)}
    {@const f=part(p,.18+.015*s.i,.29+.015*s.i)}
    {#if f>0}<g transform="translate({mix(126,151+s.x*48,f)} {mix(pourY,lipY-2+6.6*s.y,f*f)}) rotate({s.angle+90*f})">{@render pea()}</g>{/if}
  {/each}
  {#if p<.87}
    <g transform="translate({126-40*ease(p,.71,.87)} {pourY-20*ease(p,.71,.87)}) rotate({107*tipped})" opacity={1-ease(p,.78,.87)}>
      <path d="M-48 -1 H0 V42 Q-23 51 -48 42Z" fill="#c7ccc3" stroke="#687676" />
      <path d="M-48 7 Q-22 14 0 7 V34 Q-22 43 -48 34Z" fill="#68a29b" stroke="none" />
      <g transform="translate(-25 23) scale(1.48)">{@render pea()}</g>
      <path d="M-46 39 Q-26 46 -2 39" stroke="#8d9f9e" fill="none" />
      <ellipse cx="-24" cy="-1" rx="24" ry="6.3" fill="#687b7b" stroke="#a5b4b1" stroke-width="2" />
    </g>
  {/if}
{/snippet}

{#snippet courgette()}
  {@const wash=ease(p,.02,.08)-ease(p,.16,.22)}
  {@const trims=2*part(p,.22,.37)}
  {@const tr=Math.min(1,Math.floor(trims))}
  {@const ft=trims-tr}
  {@const trimmed=tr+Number(ft>=.52)}
  {@const seam=ease(p,.4,.55)}
  {@const open=ease(p,.55,.61)}
  {@const cuts=6*part(p,.62,.97)}
  {@const k=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-k}
  {@render board()}
  <g transform="translate(78 121) scale(1.68 1.38)">
    <defs><g id="{id}-z">{@render zucchini()}</g></defs>
    {#each [-1,1] as side,h (side)}
      {@const touch=h?.59:.42}
      {@const done=k+Number(f>=touch)}
      {@const left=done ? zEdges[done] : trimmed>=1 ? 7 : -10}
      {@const right=trimmed===2?89:98}
      <clipPath id="{id}-half{h}"><rect x="-11" y={h?0:-17} width="111" height="17" /></clipPath>
      <g transform="translate(0 {side*7.7*open})">
        {#if done<6}
          <clipPath id="{id}-rest{h}"><rect x={left} y="-20" width={right-left} height="40" /></clipPath>
          <g clip-path="url(#{id}-rest{h})"><g clip-path="url(#{id}-half{h})"><use href="#{id}-z" /></g>
            <path d="M7 0 H89" stroke="#d7df93" stroke-width={2.2*open} />
          </g>
        {/if}
        {#each zEdges.slice(1) as end,j (end)}
          {#if j<done || done===6}
            {@const turn=ease(cuts-Math.min(j,5),touch,.94)}
            {@const cx=(end+zEdges[j])/2}
            <g transform="translate({(j-5)*3*turn} {side*(j%2)*2*turn})">
              <clipPath id="{id}-z{h}-{j}"><rect x={zEdges[j]} y={h?0:-17} width={end-zEdges[j]} height="17" /></clipPath>
              <use href="#{id}-z" clip-path="url(#{id}-z{h}-{j})" opacity={1-turn} />
              <g transform="translate({cx} {side*3}) scale({.59*turn} {.83*(h?1:-1)})" opacity={turn}>{@render halfMoon(0)}</g>
            </g>
          {/if}
        {/each}
      </g>
    {/each}
    {#each [-1,1] as side,i (side)}
      {#if trimmed>i}
        {@const away=ease(trims-i,.52,.9)}
        <clipPath id="{id}-end{i}"><rect x={i?89:-10} y="-18" width={i?12:17} height="38" /></clipPath>
        <g transform="translate({side*(8+8*ease(p,.37,.45))*away} {-16*away}) rotate({side*14*away} {i?91:3} 0)"><use href="#{id}-z" clip-path="url(#{id}-end{i})" /></g>
      {/if}
    {/each}
    {#if seam>0 && open<1}<path d="M7 0 H{7+82*seam}" stroke="#d4ddad" stroke-width="1.45" opacity={1-open} />{/if}
  </g>
  {#if p<.22}<g opacity={1-ease(p,.17,.22)}>{@render shower(106+102*ease(p,.03,.18),48,59,wash)}</g>
  {:else if p<.39}
    {@const down=ease(ft,.08,.52)-ease(ft,.59,.86)}
    <g opacity={1-ease(p,.37,.39)}><ChefKnife transform="translate({78+1.68*(tr?89:mix(7,89,ease(ft,.86,1)))} {69+67*down}) rotate({-35-71*down}) scale(.68) translate(48 22)" /></g>
  {:else if p<.615}
    <g opacity={1-ease(p,.55,.615)}><ChefKnife transform="translate({78+1.68*(7+82*seam)} {121-29*(1-ease(p,.39,.4))}) rotate(-8) scale(-.61 .61) translate(48 22)" /></g>
  {:else if p<.996}
    {@const tipY=f<=.42 ? mix(65,118,ease(f,.045,.42)) : f<=.59 ? mix(118,147,ease(f,.42,.59)) : mix(147,65,ease(f,.63,.86))}
    <g opacity={1-ease(p,.97,.996)}><ChefKnife transform="translate({78+1.68*mix(zEdges[k+1],zEdges[Math.min(k+2,6)],ease(f,.86,1))} {tipY}) rotate({-35-70*ease(tipY,65,112)}) scale(.67) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet springOnions()}
  {@const rinse=ease(p,.015,.07)-ease(p,.18,.235)}
  {@const dry=ease(p,.245,.31)-ease(p,.38,.44)}
  {@const total=12*part(p,.45,.97)}
  {@const cut=Math.min(11,Math.floor(total))}
  {@const f=total-cut}
  {@render board()}
  <defs>
    <linearGradient id="{id}-green"><stop stop-color="#f3efd2"/><stop offset=".28" stop-color="#c6d6a0"/><stop offset=".55" stop-color="#7fa55b"/><stop offset="1" stop-color="#50844c"/></linearGradient>
  </defs>
  {#each stalkRows as y,r (y)}
    {@const contact=.35+r*.125}
    {@const done=cut+Number(f>=contact)}
    {#if done<12}
      <clipPath id="{id}-stalk{r}"><rect x={scallionEdges[done]} y={y-10} width="181" height="21" /></clipPath>
      <g clip-path="url(#{id}-stalk{r})" transform="translate(0 0)">
        <g transform="translate(0 {y})" stroke-width="1.25" stroke="#668454">
          <path d="M76 -4 Q84 -8 97 -4 Q115 -2 137 -3 Q177 -6 218 -6 L244 -5 Q225 -2 205 -1 L149 4 Q115 1 98 4 Q82 9 75 4 Q72 1 76 -4Z" fill="url(#{id}-green)" />
          <path d="M149 0 Q185 0 233 4 Q209 5 192 4 L153 3Z" fill="#78a15b"/><path d="M80 0 q6 -3 13 -2" fill="none" stroke="#fff4d4" />
        </g>
      </g>
    {/if}
    {#each scallionEdges.slice(1) as end,j (end)}
      {#if j<done || done===12}
        {@const move=ease(total-Math.min(j,11),contact,.91)}
        {@const mid=(end+scallionEdges[j])/2}
        <g transform="translate({mid+(j-6)*2.6*move} {y+(j%2?2:-2)*move}) rotate({(j%3-1)*17*move}) scale(1.6 1.9)">{@render ring(j<4?0:1+j%2)}</g>
      {/if}
    {/each}
    {#if p<.43}
      {#each [103,145,185,211] as x,i (x)}<ellipse cx={x+i%2*4} cy={y-1} rx="2.9" ry="1.4" fill="#d5ece0" stroke="none" opacity={ease(p,.04+i*.026,.09+i*.026)-ease(p,.285+i*.018,.315+i*.018)} />{/each}
    {/if}
  {/each}
  {#if p<.24}<g opacity={1-ease(p,.19,.24)}>{@render shower(102+110*ease(p,.035,.18),42,90,rinse)}</g>
  {:else if p<.45}<g transform="translate({109+91*ease(p,.29,.39)} {60+55*dry}) rotate(-7) scale(.95)" opacity={ease(p,.24,.26)-ease(p,.4,.45)}>{@render towel(ease(p,.29,.37))}</g>
  {:else if p<.995}
    {@const y=f<.35?mix(64,106,ease(f,.04,.35)):f<.6?106+(f-.35)*160:mix(146,64,ease(f,.62,.86))}
    <g opacity={1-ease(p,.97,.995)}><ChefKnife transform="translate({mix(scallionEdges[cut+1],scallionEdges[Math.min(12,cut+2)],ease(f,.86,1))} {y}) rotate({-33-72*ease(y,64,106)}) scale(.71) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===1}{@render mushrooms()}
{:else if step===2}{@render aromatics()}
{:else if step===3}{@render chickpeas()}
{:else if step===6}{@render courgette()}
{:else if step===9}{@render springOnions()}{/if}
