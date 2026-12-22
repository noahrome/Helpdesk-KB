module.exports = {
  apps: [{
    name: 'sgk-feedback', cwd: 'D:\\sgk',
    script: './feedback-server.cjs',
    env: { NODE_ENV: 'production', SGK_FEEDBACK_FILE: 'D:\\sgk\\data\\suggestions.jsonl' },
    autorestart: true, max_restarts: 10, restart_delay: 3000, time: true
  }]
};
