import { useState } from "react";
import Navbar from "./components/Navbar";
import AppRoutes from "./routes/AppRoutes";

function App() {
  const [user,setUser] = useState(null);
  function handleLogout() {
    setUser(null);
  }
 return (
   <>
     <Navbar user={user} onLogout={handleLogout}/>

     <main>
       <AppRoutes user = {user} setUser={setUser}/>
     </main>
   </>
 );
}

export default App;
