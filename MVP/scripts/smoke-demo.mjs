import { chromium, expect } from '@playwright/test';
const browser=await chromium.launch({headless:true});
const page=await browser.newPage({ timezoneId: process.env.DEMO_TIMEZONE || "Asia/Kolkata" });
const errors=[];page.on('pageerror',e=>errors.push(e.message));
try {
 await page.goto(process.env.DEMO_URL || 'http://localhost:3001');
 await page.getByRole('button',{name:/Reset demo/}).click();
 await expect(page.getByText('4 planned',{exact:true})).toBeVisible();
 await page.getByRole('button',{name:'Add & predict'}).click();
 await expect(page.getByText('Add a title, positive estimate, and deadline to continue.',{exact:true})).toBeVisible();
 await page.getByLabel('Task title').fill('Evaluation smoke report');
 await page.getByLabel('Deadline',{exact:true}).fill('2026-12-01T15:00');
 await page.getByRole('button',{name:'Add & predict'}).click();
 const row=()=>page.getByRole('listitem').filter({has:page.getByRole('heading',{name:'Evaluation smoke report',exact:true})});
 await expect(row()).toContainText('95m');
 await page.reload();await expect(row()).toContainText('95m');
 await row().getByRole('button',{name:'+35m delay',exact:true}).click();
 await expect(row()).toContainText('130m');
 await row().getByLabel('Actual minutes for Evaluation smoke report').fill('100');
 await row().getByRole('button',{name:'Complete',exact:true}).click();
 await expect(row().getByText('Completed',{exact:true})).toBeVisible();
 if(process.env.VERIFY_DEMO_DB==='1') {
  const { PrismaClient }=await import('@prisma/client'); const db=new PrismaClient();
  try {
   const history=await db.taskHistory.findMany({where:{title:'Evaluation smoke report'}});
   if(history.length!==1 || history[0].actualMinutes!==100)throw new Error('Completion history mismatch');
   console.log('PASS: SQLite completion snapshot stores actualMinutes=100.');
  } finally {await db.$disconnect();}
 }
 await page.getByRole('button',{name:/Reset demo/}).click();
 await expect(page.getByText('4 planned',{exact:true})).toBeVisible();
 await expect(page.getByRole('heading',{name:'Evaluation smoke report',exact:true})).toHaveCount(0);
 if(errors.length)throw new Error(errors.join('\n'));
 console.log('PASS: reset, validation, create 95m, reload persistence, delay 130m, completion, final reset; no browser errors.');
} finally {await browser.close();}
