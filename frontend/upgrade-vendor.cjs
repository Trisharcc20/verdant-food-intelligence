// Optional online upgrade for the checked-in offline demo assets.
const fs = require('fs'); const path=require('path');
for(const [pkg,file] of [['react','react.js'],['react-dom','react-dom.js']]){
 const root=path.dirname(require.resolve(pkg+'/package.json'));
 fs.copyFileSync(path.join(root,'umd',pkg+'.production.min.js'),path.join(__dirname,'vendor',file));
 fs.copyFileSync(path.join(root,'LICENSE'),path.join(__dirname,'vendor',pkg+'-LICENSE.txt'));
}
console.log('Updated React 18.3.1 vendor assets. Re-run browser smoke tests.');
