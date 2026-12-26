import { build } from "/home/user/zengmcloud/node_modules/rolldown/dist/index.mjs";
await build({ input: "/home/user/zengmcloud/src/zz_harness.tsx", cwd: "/home/user/zengmcloud", output: { file: "/tmp/o/srv/bundle.js", format: "iife" },
  transform: { jsx: "react-jsx", define: { __NODE_ENV: "\"production\"", "process.env.NODE_ENV": '"production"', __SPORT: '"basketball"' } }, logLevel: "silent" });
