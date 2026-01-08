
import React, { useState } from 'react';

function UserProfile({ userData }) {
    const [html, setHtml] = useState('');
    
    // Dangerous HTML rendering - line 7
    useEffect(() => {
        fetch(`/api/user/${userData.id}`)
            .then(res => res.text())
            .then(data => {
                setHtml(data);  // Rendering raw HTML!
            });
    }, [userData.id]);
    
    return <div dangerouslySetInnerHTML={{__html: html}} />;  // XSS risk
}
