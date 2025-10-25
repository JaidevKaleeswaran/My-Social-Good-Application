import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import './ProgressChart.css';

function ProgressChart({ progressData }) {
  // Prepare data for bar chart (problems by subject)
  const barData = Object.keys(progressData).map(subject => ({
    subject: subject.charAt(0).toUpperCase() + subject.slice(1),
    solved: progressData[subject].solved,
    correct: progressData[subject].correct,
    incorrect: progressData[subject].incorrect
  }));

  // Prepare data for pie chart (overall correct vs incorrect)
  const totalCorrect = Object.values(progressData).reduce((sum, s) => sum + s.correct, 0);
  const totalIncorrect = Object.values(progressData).reduce((sum, s) => sum + s.incorrect, 0);
  const totalChecked = Object.values(progressData).reduce((sum, s) => sum + s.checkedAnswer, 0);

  const pieData = [
    { name: 'Correct', value: totalCorrect },
    { name: 'Incorrect', value: totalIncorrect },
    { name: 'Checked Answer', value: totalChecked }
  ];

  const COLORS = ['#48bb78', '#f56565', '#ed8936'];

  return (
    <div className="progress-charts">
      <div className="chart-section">
        <h3>Problems Solved by Subject</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={barData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="subject" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="solved" fill="#667eea" name="Total Solved" />
            <Bar dataKey="correct" fill="#48bb78" name="Correct" />
            <Bar dataKey="incorrect" fill="#f56565" name="Incorrect" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-section">
        <h3>Overall Performance Distribution</h3>
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie
              data={pieData}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
              outerRadius={100}
              fill="#8884d8"
              dataKey="value"
            >
              {pieData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default ProgressChart;

