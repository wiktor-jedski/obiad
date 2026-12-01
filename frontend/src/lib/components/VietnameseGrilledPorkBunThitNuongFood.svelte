<svelte:options namespace="svg" />
<script module lang="ts">
  import { disc } from './FalafelPitaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { shoulder, pork, eggRoll, rollCut, cucumber, coin, chip, mince, aromatics, marinade };
  export const trayPork = [[86,92,-7],[135,92,4],[183,93,-8],[231,92,3],[82,122,6],[133,121,-8],[184,123,5],[237,123,-6]];
  export const trayRolls = [[100,94,-6],[213,94,5],[97,125,4],[218,125,-6]];
  export const bowlPork = [[-46,-5,-9],[-18,-9,4],[15,-9,-8],[44,-4,4],[-44,4,8],[-14,4,-5],[17,5,4],[46,4,-9]];
  export const bits = sites(36);
  export const sauce = '#865231';
  const face='M-21 -2Q-22 -8 -14 -10Q-6 -14 2 -10Q10 -12 18 -6Q24 -2 18 4Q13 11 4 9Q-5 12 -14 8Q-21 7 -21 -2Z';
</script>

{#snippet shoulder()}
  <path d="M91 115Q87 98 99 88Q113 75 131 80Q146 71 163 78Q183 74 197 84Q213 90 215 107Q214 124 201 131Q185 136 164 129Q149 135 134 129Q105 133 91 115Z" fill="#d68f87" stroke="#9b655c"/>
  <path d="M92 99Q96 84 111 80Q121 77 131 80Q153 71 163 78Q189 72 204 90Q187 84 173 87Q162 90 153 85Q144 82 132 89Q123 93 114 87Q101 88 92 99Z" fill="#f2d8be" stroke="#cf9d8b" stroke-width="1.2"/>
  <path d="M94 111Q106 99 121 106T149 102Q158 97 169 105Q179 112 192 102L208 99 M115 122Q130 113 141 117Q151 121 160 114 M166 125Q184 115 205 119" fill="none" stroke="#f2c8b7" stroke-width="2.6"/>
{/snippet}
{#snippet pork(i:number, coat=0, baked=0, char=0)}
  <g transform="scale({.91+.045*(i%4)} {i===6?1.12:.94})" stroke-width="1.3">
    <path d={face} transform="translate(0 1.8)" fill="#a46954" stroke="#81503c"/>
    <path d={face} fill={`rgb(${224-48*coat+22*baked-22*char} ${148-31*coat+25*baked-39*char} ${140-63*coat+23*baked-52*char})`} stroke={baked>.7?'#975b3c':'#b27465'}/>
    <path d="M-18 1Q-13 -6 -6 -3T5 -4Q10 -8 16 -4 M-6 7Q0 3 6 5T16 2" fill="none" stroke={`rgb(${249-21*coat-6*char} ${207-35*coat-24*char} ${181-49*coat-25*char})`} stroke-width="1.7"/>
    <path d="M-19 -3Q-14 -10 -8 -9L-11 -6 -15 -5 -16 -2Z M3 -8Q11 -10 17 -6L11 -6 8 -4Z M10 7Q15 7 19 1L16 2 13 3Z M-8 3l4 -2 2 1 -3 2Z" fill="#653822" stroke="none" opacity={char}/>
    <g fill="#66442e" opacity={coat} stroke="none"><ellipse cx="-10" cy="1" rx="1" ry=".8"/><ellipse cx="7" cy="-2" rx="1.1" ry=".65"/></g>
  </g>
{/snippet}
{#snippet eggRoll(hot=1)}
  <path d="M-43 -6Q-41 -11 -34 -11L31 -10Q42 -11 44 -4L43 6Q42 11 34 11L-34 10Q-43 10 -44 4Z" fill={`rgb(${221+4*hot} ${174-17*hot} ${104-27*hot})`} stroke="#a57140" stroke-width="1.6"/>
  <path d="M-37 -8Q-26 -6 -22 -4L6 8Q12 10 16 6L34 -7 M-42 -5Q-37 -3 -38 5 M39 -7Q34 0 37 8" fill="none" stroke="#bb8649" stroke-width="1.6"/>
  <path d="M-29 -6l7 1m33 9 10 -5 M-11 0l2 .7 M25 3l2 -1" stroke="#f7d79a" fill="none" stroke-width="1.8"/>
  <g stroke="#bb8547" stroke-width="1.5"><path d="m-31 4 1 -.4m12 1.8 1.7 -.7m12 -9 2 .3m15 4 1 -.5"/></g>
{/snippet}
{#snippet rollCut(i:number)}
  <path d="M-14 -6q0 -4 5 -6l20 1q5 .5 6 5v10q-1 6 -6 6l-19 -1Z" fill="#daa058" stroke="#a26d37" stroke-width="1.25"/>
  <path d="M-5 -9l13 6 6 -5 M4 4l6 2" fill="none" stroke="#efc583" stroke-width="1.4"/>
  <ellipse cx="-8" rx="8.5" ry="10.8" fill="#f5d399" stroke="#a97744" stroke-width="1.2"/>
  <ellipse cx="-8" rx="6.4" ry="8.1" fill="#a87e54" stroke="#ccac72" stroke-width="1"/>
  <g transform="rotate({i%3*13} -8 0)"><path d="M-11 -4l5 3 -2 2 -4 -2Z" fill="#eac899" stroke="none"/><path d="m-6 3 -3 3m0 -10 3 -1" stroke="#88965b" stroke-width="2"/><path d="m-12 2 2 1m4 -2 1 -2" stroke="#744f39" stroke-width="1.7"/></g>
{/snippet}
{#snippet cucumber()}
  <path d="M-47 -5q2 -7 11 -7Q-8 -10 13 -12L36 -13q13 -.5 14 10q2 12 -10 15l-16 -.2q-15 0 -29 1L-35 12q-14 0 -12 -17Z" fill="#71924e" stroke="#4c713d" stroke-width="1.5"/>
  <path d="M-40 -5Q-14 -4 10 -7L39 -8 M-33 6q28 2 51 -2" stroke="#9abb69" stroke-width="2" fill="none"/>
  <path d="M-34 -8h2m19 10h1m13 -5h2m26 10h1" stroke="#b0c77b" stroke-width="1.8"/>
{/snippet}
{#snippet coin()}
  <ellipse cy="1" rx="13.5" ry="14" fill="#76974e" stroke="#56773e" stroke-width="1.3"/>
  <g transform="scale(.94)">{@render disc(false)}</g>
{/snippet}
{#snippet chip(i:number)}<path transform="rotate({i*47})" d="m-2.8 .2 1.6 -2.4 3.2 .1 1.1 2.2 -1.9 1.8 -3 -.3Z" fill={i%3===0?'#b87737':i%3===1?'#e1ae6b':'#f3d09a'} stroke="#895d35" stroke-width=".95"/>{/snippet}
{#snippet mince(i:number)}<path d="m-2 .4 .7 -2.1 2.5 -.2 1.2 1.8 -1.7 1.4 -2.3 -.1Z" fill={i%3?'#ebbec4':'#f3e5b7'} stroke={i%3?'#bb9299':'#c3ac82'} stroke-width=".6"/>{/snippet}
{#snippet aromatics(stir=0)}
  {#each bits as b (b.i)}<g transform="translate({b.x*(44+4*Math.sin(stir))+4*Math.sin(stir+b.i)*Math.sin(stir)} {b.y*9+1.6*Math.sin(stir)*Math.cos(b.i)}) rotate({b.angle+10*stir})">{@render mince(b.i)}</g>{/each}
{/snippet}
{#snippet marinade(level:number,blend=1)}
  {#if level>0}<ellipse rx={63*Math.sqrt(level)} ry={13.5*Math.sqrt(level)} fill={sauce} stroke="none"/><path d="M-44 -2q9 -5 19 -5m42 15q13 1 24 -4" stroke="#c69658" stroke-width="1.6" opacity={ease(level,.65,1)*mix(.4,1,blend)} fill="none"/>{/if}
{/snippet}
