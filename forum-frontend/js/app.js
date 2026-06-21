const postsContainer = document.getElementById('posts');

fetch('http://127.0.0.1:5000/posts')
    .then(response => response.json())
    .then(posts => {
        posts.forEach(post => {
            const postDiv = document.createElement('div');
            postDiv.innerHTML = `
                <h2>${post.title}</h2>
                <p>${post.content}</p>
            `;
            postsContainer.appendChild(postDiv);
        });
    })
    .catch(error => console.error('Error fetching posts:', error));
