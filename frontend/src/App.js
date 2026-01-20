import NavBar from "./components/NavBar";
import Body from "./components/Body";
import { Box } from '@mui/material';

function App() {
  return (
    <div className="App">
      <Box sx={{ 
        bgcolor: "#0B0B0B",
        minHeight: '100vh',
        fontFamily: 'Montserrat'
      }}>
        <NavBar/>
        <Body/>
      </Box>
    </div>
  );
}

export default App;
