import './LessonContent.css';

function LessonContent({ unit }) {
  const formatContent = (content) => {
    return content.split('\n').map((line, index) => {
      // Handle headings
      if (line.startsWith('# ')) {
        return <h1 key={index}>{line.substring(2)}</h1>;
      } else if (line.startsWith('## ')) {
        return <h2 key={index}>{line.substring(3)}</h2>;
      } else if (line.startsWith('### ')) {
        return <h3 key={index}>{line.substring(4)}</h3>;
      }
      // Handle bold text
      else if (line.includes('**')) {
        const parts = line.split('**');
        return (
          <p key={index}>
            {parts.map((part, i) => 
              i % 2 === 1 ? <strong key={i}>{part}</strong> : part
            )}
          </p>
        );
      }
      // Handle list items
      else if (line.trim().startsWith('- ')) {
        return <li key={index}>{line.trim().substring(2)}</li>;
      }
      // Handle numbered lists
      else if (/^\d+\./.test(line.trim())) {
        return <li key={index}>{line.trim().replace(/^\d+\.\s*/, '')}</li>;
      }
      // Regular paragraph
      else if (line.trim()) {
        return <p key={index}>{line}</p>;
      }
      return null;
    });
  };

  return (
    <div className="lesson-content">
      <h2 className="lesson-title">{unit.name}</h2>
      <div className="lesson-body">
        {formatContent(unit.content)}
      </div>
    </div>
  );
}

export default LessonContent;

