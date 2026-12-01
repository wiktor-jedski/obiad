<svelte:options namespace="svg" />
<script lang="ts">
  import type { Snippet } from 'svelte';
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  let {motor=true,closed=0,run=0,children}:{motor?:boolean;closed?:number;run?:number;children?:Snippet}=$props();
  const id=$props.id();
</script>
<defs>
  <clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46"/></clipPath>
  <clipPath id="{id}-lid"><rect x="115" y="35" width="78" height="22"/></clipPath>
  <clipPath id="{id}-glass"><path d="M-37 -42 H27 L21 31 Q5 37 -17 32 L-27 -31Z"/></clipPath>
</defs>
{#if motor}<g transform="translate(-158 -99)"><g clip-path="url(#{id}-motor)"><Blender step={8} progress={run>.05?.5:0}/></g></g>{/if}
{@render jug(0,0,0)}
<g clip-path="url(#{id}-glass)">{@render children?.()}</g>
<path d="M-25 -29l4 28 M16 -21h6m-7 9h6m-6 9h5m-6 9h6" fill="none" stroke="#e9f2e7" stroke-width="1.4"/>
{#if closed>0}<g transform="translate({39*(1-closed)-158} {-32*(1-closed)-99})" opacity={closed}><g clip-path="url(#{id}-lid)"><Blender step={8} progress={1}/></g></g>{/if}
