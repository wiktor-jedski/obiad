<script lang="ts">
  import { QueryClientProvider } from "@tanstack/svelte-query";
  import { queryClient } from "../../queryClient";
  import PrototypeRouter from "./PrototypeRouter.svelte";
</script>

<QueryClientProvider client={queryClient}>
  <PrototypeRouter />
</QueryClientProvider>
