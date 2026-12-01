<svelte:options namespace="svg" />

<script module lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  export { palmRound };
</script>

<script lang="ts">
  let { step, progress: p }: {step: number; progress: number} = $props();
  const id = $props.id();
  const rows = [89, 107, 125, 145, 157];
  const palmSections = Array.from({length:6}, (_, i) => i);
  const onionSections = Array.from({length:10}, (_, i) => i);
  const rods = [[-19,-4,-12],[14,-3,19],[-5,4,4]];
  const droplets = [-34,-19,-7,11,26];
</script>

{#snippet palmRound()}
  <path d="M-11 -1 Q-10 -8 0 -8 Q11 -8 11 -1 L10 3 Q7 9 -3 8 Q-12 7 -11 -1Z" fill="#d5bb87" stroke="#987e57" stroke-width="1.1"/>
  <ellipse cy="-1.6" rx="10.6" ry="6.4" fill="#fff0c9" stroke="#b69b6b" stroke-width="1.1"/>
  <path d="M7 -.9 C9 -6 -4 -8 -7 -3 C-10 2 0 5 5 1.6 C8 -.7 3 -4.7 -1.5 -3.1 C-5 -2 -3.8 .8 -.6 .9 L1.5 .4" fill="none" stroke="#d7bf8c" stroke-width="1.15"/>
{/snippet}

{#snippet palm()}
  <!-- Canned palm is a short cylinder with fibrous sides and nested leaf bases. -->
  <path d="M-41 -7.3 Q-15 -8.7 41 -7.8 Q48 -6 46 1 Q46 8 40 8 L-41 7.4Z" fill="#ead4a6" stroke="#aa8c61" stroke-width="1.25"/>
  <path d="M-37 -4.4 Q-4 -5.8 39 -5 M-37 1 Q-3 -.5 30 1 M-29 5 Q6 3.8 42 5" fill="none" stroke="#f9e7c2" stroke-width="1.35"/>
  <ellipse cx="-40.7" rx="5.1" ry="7.55" fill="#fff1cd" stroke="#b09568" stroke-width="1.1"/>
  <ellipse cx="-40.7" rx="2.65" ry="4.7" fill="none" stroke="#d5bb8c" stroke-width="1.1"/>
{/snippet}

{#snippet drain()}
  {@const tilt=ease(p,.04,.235)-ease(p,.715,.89)}
  {@const out=ease(p,.76,.98)}
  {@const x=112+30*tilt-132*out}
  {@const y=55+9*tilt-34*out}
  {@const head=part(p,.19,.28)}
  {@const tail=part(p,.64,.73)}
  {@render basin()}
  {#each droplets as dx,i (dx)}
    {@const drop=(p*6+i*.29)%1}
    {@const strength=ease(p,.28+i*.014,.35+i*.014)-ease(p,.73+i*.018,.84+i*.018)}
    {#if strength>0}<path d="M{161+dx} {145+22*drop} q-1 3 0 5" fill="none" stroke="#9fced1" stroke-width={2.2*strength} opacity={strength*(1-drop*.7)}/>{/if}
  {/each}
  <g transform="translate(161 109) scale(1.09 .92)">{@render colander()}</g>
  {#if head>tail}<path d="M{x} {y} Q{x+9} {y+12} 164 110" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#b7d4ca" stroke-width="4.3"/>{/if}
  {#each rods as [dx,dy,a],i (dx)}
    {@const at=.24+i*.118}
    {@const fall=part(p,at,at+.212)}
    {#if fall>0}
      <g transform="translate({mix(134,161+dx,fall)} {mix(40.5,107+dy,fall*fall)}) rotate({mix(71,a,ease(fall,.25,1))}) scale(.54 .66)">
        <clipPath id="{id}-tip{i}"><rect x={46-92*ease(fall,0,.60)} y="-11" width="94" height="22"/></clipPath>
        <g clip-path="url(#{id}-tip{i})">{@render palm()}</g>
      </g>
    {/if}
  {/each}
  {#if out<1}<g transform="translate({x} {y}) rotate({119*tilt}) scale(1.21) translate(-18 0)">
    {@render openedCan('corn',0)}
    <path d="M-18.7 9.4 Q0 15.4 18.7 9.4 V31 Q0 37 -18.7 31Z" fill="#688c68" stroke="#637665" stroke-width=".8"/>
    <g transform="translate(0 22) rotate(-17) scale(.30 .60)">{@render palm()}</g>
    {#if p<.69}<ellipse rx={16*(1-ease(p,.21,.69))} ry={3.4*(1-ease(p,.21,.69))} fill="#c5cdb1" stroke="none"/>
      {#each rods as rod,i (rod)}{#if p<.245+i*.118}<ellipse cx={-8+i*7} cy={i%2-1} rx="3.2" ry="1.7" fill="#eddcb5" stroke="#a89572" stroke-width=".65"/>{/if}{/each}
    {/if}
  </g>{/if}
{/snippet}

{#snippet scallion()}
  <g stroke="#6b8859" stroke-width="1.1">
    <path d="M-61 -1.2 Q-58 -7.1 -48 -4.8 Q-37 -2.7 -25 -3 Q9 -4.7 61 -5.2 L64 -4.1 Q29 -.4 -9 2.4 L-34 2.3 Q-48 5.7 -57 4.3 Q-62 3.3 -61 -1.2Z" fill="url(#{id}-stalk)"/>
    <path d="M-3 -.5 Q21 -1.6 62 2.3 L57 4.3 Q30 2.4 3 3.1Z" fill="#7aa25c"/>
    <path d="M-57 -.6 Q-55 -2.7 -49 -2.5 M-36 -.5 l20 -.4" stroke="#fffae0" fill="none"/>
  </g>
{/snippet}

{#snippet slice()}
  {@const onion=p>=.48}
  {@const time=onion ? 9*part(p,.48,.965) : 5*part(p,.022,.458)}
  {@const n=Math.min(onion?8:4, Math.floor(time))}
  {@const f=time-n}
  {@const startY=onion?131:73}
  {@const endY=onion?164:134}
  {@const down=part(f,.08,.66)-ease(f,.70,.85)}
  {@const pitch=onion?12.8:15.5}
  {@const left=onion?101:126}
  {@render board()}
  <defs><linearGradient id="{id}-stalk"><stop stop-color="#f2edcd"/><stop offset=".22" stop-color="#dadfb6"/><stop offset=".48" stop-color="#a4bc77"/><stop offset="1" stop-color="#4e8556"/></linearGradient></defs>
  {#each rows as y,r (y)}
    {@const green=r>=3}
    {@const sections=green?onionSections:palmSections}
    {@const width=green?12.8:15.5}
    {@const boundary=green?101:126}
    {@const center=boundary+width*sections.length/2}
    {@const t=green?(onion?time:0):(onion?5:time)}
    {@const hit=.08+.58*((y+(green?3:6))-(green?131:73))/((green?164:134)-(green?131:73))}
    {@const done=Math.min(sections.length-1,Math.max(0,Math.floor(t+1-hit)))}
    {#if done<sections.length-1}
      <clipPath id="{id}-uncut{r}"><rect x={done?boundary+width*done:boundary-3} y={y-10} width={sections.length*width+6} height="20"/></clipPath>
      <g clip-path="url(#{id}-uncut{r})"><g transform="translate({center} {y})">{#if green}{@render scallion()}{:else}{@render palm()}{/if}</g></g>
    {/if}
    {#each sections as i (i)}
      {#if i<done || done===sections.length-1}
        {@const released=ease(t-Math.min(i,sections.length-2),hit,hit+.31)}
        {@const last=i===sections.length-1}
        {@const dx=(last?5:-(sections.length-i)*2.65)*released}
        {@const dy=(green?(i%2-.5)*1.8:(i%2-.5)*2.4)*released}
        {@const middle=boundary+(i+.5)*width}
        {#if released<1}
          <clipPath id="{id}-band{r}-{i}"><rect x={middle-width/2-(i===0?2:0)} y={y-10} width={width+(i===0||last?2:0)} height="20"/></clipPath>
          <g transform="translate({dx} {dy})" opacity={1-released}><g clip-path="url(#{id}-band{r}-{i})"><g transform="translate({center} {y})">{#if green}{@render scallion()}{:else}{@render palm()}{/if}</g></g></g>
        {/if}
        <g transform="translate({middle+dx} {y+dy}) rotate({(i%3-1)*11*released}) scale({green?1.13:.76} {green?1.22:.86})" opacity={released}>
          {#if green}{@render ring(i<3?0:1+i%2)}{:else}{@render palmRound()}{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {@const knifeX=left+(n+1+ease(f,.85,1)*Number(n<(onion?8:4)))*pitch}
  {@const lift=onion?ease(p,.965,1):ease(p,.458,.48)}
  <g opacity={(1-lift)*(onion?ease(p,.48,.498):1)}><ChefKnife transform="translate({knifeX} {mix(startY,endY,down)-4*lift}) rotate(-111) scale(.52) translate(48 22)"/></g>
{/snippet}

{#if step===1}{@render drain()}{:else if step===2}{@render slice()}{/if}
