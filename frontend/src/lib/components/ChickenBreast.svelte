<svelte:options namespace="svg" />

<script module lang="ts">
  /** Silhouette shared by the whole breast and its cut or coated sections. */
  export const breastOutline =
    "M97 125 Q94 110 107 99 Q122 87 144 92 Q161 95 177 106 Q198 118 209 136 Q214 145 199 148 Q174 153 145 151 Q119 153 105 145 Q99 141 97 125Z";
</script>

<script lang="ts">
  let { cooked = false }: { cooked?: boolean } = $props();
</script>

<path
  d={breastOutline}
  fill={cooked ? "#bd9069" : "#de9791"}
  stroke={cooked ? "#86634b" : "#9c6660"}
/>
<path
  d="M99 123 Q97 108 114 99 Q132 89 153 99 C169 105 185 116 198 131 Q166 116 145 123 Q114 135 99 123Z"
  fill={cooked ? "#d6ac81" : "#efb6ad"}
  stroke="none"
/>
<path
  d="M107 125 Q119 108 146 103 M108 132 Q131 116 153 113 M117 138 Q141 125 162 122 M150 142 q19 -7 33 -6"
  stroke={cooked ? "#ead2b4" : "#f2c5b9"}
  stroke-width="1.6"
  fill="none"
/>
