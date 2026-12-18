#!/usr/bin/env node
'use strict';
const crypto = require('crypto');
const fs = require('fs');
const { MANIFEST } = require('../index.js');

const args = process.argv.slice(2);
if (args.includes('--manifest')) {
  console.log(JSON.stringify(MANIFEST, null, 2));
  process.exit(0);
}
const vIdx = args.indexOf('--verify');
if (vIdx !== -1 && args[vIdx + 1]) {
  const file = args[vIdx + 1];
  const hash = crypto.createHash('sha256');
  const stream = fs.createReadStream(file);
  stream.on('data', chunk => hash.update(chunk));
  stream.on('end', () => {
    const digest = hash.digest('hex');
    console.log('SHA-256:', digest);
    const match = Object.entries(MANIFEST.artifacts).find(([, h]) => h === digest);
    if (match) {
      console.log(`MATCH: Authentic official FusionFall Reborn v1.7.1 artifact (${match[0]})`);
      process.exit(0);
    }
    console.error('MISMATCH: Digest does not match published v1.7.1 GitHub Release checksums!');
    process.exit(1);
  });
  return;
}
const uIdx = args.indexOf('--validate-ui');
if (uIdx !== -1 && args[uIdx + 1]) {
  const doc = JSON.parse(fs.readFileSync(args[uIdx + 1], 'utf8'));
  if (doc.format !== 'ff-ui-layout' || !Array.isArray(doc.elements)) {
    console.error('INVALID ff-ui-layout JSON');
    process.exit(1);
  }
  console.log(`VALID ff-ui-layout: ${doc.name} (${doc.elements.length} widgets)`);
  process.exit(0);
}
console.log('Usage: fusionfall-reborn-verify [--manifest | --verify <file> | --validate-ui <json>]');
