const all = require('./content-pilihan.js');
module.exports = { posts: all.posts.filter(p => p.folder.startsWith('03_')) };
