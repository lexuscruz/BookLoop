import {spawn} from 'node:child_process';
const args=process.argv.slice(2),i=args.indexOf('--port');
const port=i>=0?args[i+1]:(process.env.PORT||'3000');
const child=spawn(process.env.PHP_BINARY||'php',['-S',`0.0.0.0:${port}`,'-t','public'],{stdio:'inherit'});
child.on('error',()=>{console.error('PHP no está disponible en PATH.');process.exit(1);});
child.on('exit',code=>process.exit(code||0));
for(const signal of ['SIGINT','SIGTERM'])process.on(signal,()=>child.kill(signal));
