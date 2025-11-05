import './App.css'
import "primereact/resources/themes/arya-green/theme.css";  
import "primereact/resources/primereact.min.css";                  
import "primeicons/primeicons.css";                               
import 'primeflex/primeflex.css';                                 
//import { Button } from 'primereact/button';
import { ChatComponent } from './components/ChatComponent';


function App() {
  return (
    <ChatComponent></ChatComponent>
  );
}

export default App