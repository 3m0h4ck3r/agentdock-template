"use client";

import { motion } from "framer-motion";
import { Bot, Cpu, HardDrive, ListTodo } from "lucide-react";

export default function Home() {
  return (
    <div className="flex min-h-screen w-full flex-col bg-background text-foreground">
      <header className="sticky top-0 flex h-16 items-center gap-4 border-b bg-background px-4 md:px-6">
        <div className="flex items-center gap-2 font-semibold">
          <Bot className="h-6 w-6 text-purple-500" />
          <span>AgentDock</span>
        </div>
        <nav className="ml-auto flex gap-4 sm:gap-6">
          <a className="text-sm font-medium hover:underline underline-offset-4" href="#">Agents</a>
          <a className="text-sm font-medium hover:underline underline-offset-4" href="#">Tasks</a>
          <a className="text-sm font-medium hover:underline underline-offset-4" href="#">Memory</a>
        </nav>
      </header>
      <main className="flex flex-1 flex-col gap-4 p-4 md:gap-8 md:p-8">
        <div className="grid gap-4 md:grid-cols-2 md:gap-8 lg:grid-cols-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
            className="rounded-xl border bg-card text-card-foreground shadow-sm p-6"
          >
            <div className="flex flex-row items-center justify-between space-y-0 pb-2">
              <h3 className="tracking-tight text-sm font-medium">Running Agents</h3>
              <Bot className="h-4 w-4 text-muted-foreground" />
            </div>
            <div className="text-2xl font-bold">12</div>
            <p className="text-xs text-muted-foreground">3 currently processing</p>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4 }}
            className="rounded-xl border bg-card text-card-foreground shadow-sm p-6"
          >
            <div className="flex flex-row items-center justify-between space-y-0 pb-2">
              <h3 className="tracking-tight text-sm font-medium">Task Queue</h3>
              <ListTodo className="h-4 w-4 text-muted-foreground" />
            </div>
            <div className="text-2xl font-bold">45</div>
            <p className="text-xs text-muted-foreground">Tasks pending execution</p>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="rounded-xl border bg-card text-card-foreground shadow-sm p-6"
          >
            <div className="flex flex-row items-center justify-between space-y-0 pb-2">
              <h3 className="tracking-tight text-sm font-medium">Memory Usage</h3>
              <HardDrive className="h-4 w-4 text-muted-foreground" />
            </div>
            <div className="text-2xl font-bold">1.2 GB</div>
            <p className="text-xs text-muted-foreground">Vector store size</p>
          </motion.div>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="rounded-xl border bg-card text-card-foreground shadow-sm p-6"
          >
            <div className="flex flex-row items-center justify-between space-y-0 pb-2">
              <h3 className="tracking-tight text-sm font-medium">Worker Load</h3>
              <Cpu className="h-4 w-4 text-muted-foreground" />
            </div>
            <div className="text-2xl font-bold">68%</div>
            <p className="text-xs text-muted-foreground">Across 4 worker nodes</p>
          </motion.div>
        </div>

        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5 }}
          className="rounded-xl border bg-card text-card-foreground shadow-sm p-6 mt-4"
        >
          <h3 className="text-lg font-semibold leading-none tracking-tight mb-4">Active Agent Runs</h3>
          <div className="relative w-full overflow-auto">
            <table className="w-full caption-bottom text-sm">
              <thead className="[&_tr]:border-b">
                <tr className="border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted">
                  <th className="h-12 px-4 text-left align-middle font-medium text-muted-foreground">Agent Name</th>
                  <th className="h-12 px-4 text-left align-middle font-medium text-muted-foreground">Task Prompt</th>
                  <th className="h-12 px-4 text-left align-middle font-medium text-muted-foreground">Status</th>
                  <th className="h-12 px-4 text-left align-middle font-medium text-muted-foreground">Started</th>
                </tr>
              </thead>
              <tbody className="[&_tr:last-child]:border-0">
                <tr className="border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted">
                  <td className="p-4 align-middle font-medium">ResearchBot-01</td>
                  <td className="p-4 align-middle truncate max-w-xs">Analyze recent trends in AI agents...</td>
                  <td className="p-4 align-middle text-yellow-500">Processing</td>
                  <td className="p-4 align-middle text-right">2 mins ago</td>
                </tr>
                <tr className="border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted">
                  <td className="p-4 align-middle font-medium">DataScraper-Pro</td>
                  <td className="p-4 align-middle truncate max-w-xs">Crawl product pricing from top 3 competitors</td>
                  <td className="p-4 align-middle text-yellow-500">Processing</td>
                  <td className="p-4 align-middle text-right">Just now</td>
                </tr>
                <tr className="border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted">
                  <td className="p-4 align-middle font-medium">SupportAssistant</td>
                  <td className="p-4 align-middle truncate max-w-xs">Resolve ticket #90812 using doc memory</td>
                  <td className="p-4 align-middle text-green-500">Completed</td>
                  <td className="p-4 align-middle text-right">5 mins ago</td>
                </tr>
              </tbody>
            </table>
          </div>
        </motion.div>
      </main>
    </div>
  );
}
