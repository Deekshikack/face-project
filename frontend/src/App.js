import React from "react";
import { CssBaseline, AppBar, Toolbar, Typography, IconButton, Drawer, List, ListItemButton, ListItemIcon, ListItemText, Box } from "@mui/material";
import PersonAddAltIcon from '@mui/icons-material/PersonAddAlt';
import VerifiedUserIcon from '@mui/icons-material/VerifiedUser';
import MenuIcon from '@mui/icons-material/Menu';
import AddEmployee from "./components/AddEmployee";
import VerifyEmployee from "./components/VerifyEmployee";
import "./index.css";

export default function App() {
  const [page, setPage] = React.useState("add");
  const [open, setOpen] = React.useState(true);

  return (
    <Box className="app-container">
      <CssBaseline />
      <AppBar position="fixed" sx={{ zIndex: (theme) => theme.zIndex.drawer + 1 }}>
        <Toolbar>
          <IconButton color="inherit" edge="start" onClick={() => setOpen(!open)} sx={{ mr: 2 }}>
            <MenuIcon />
          </IconButton>
          <Typography variant="h6">Face Register & Verify</Typography>
        </Toolbar>
      </AppBar>

      <Drawer variant="persistent" open={open} sx={{
        width: 240,
        '& .MuiDrawer-paper': { width: 240, boxSizing: 'border-box', mt: '64px' }
      }}>
        <List>
          <ListItemButton selected={page === "add"} onClick={() => setPage("add")}>
            <ListItemIcon><PersonAddAltIcon /></ListItemIcon>
            <ListItemText primary="Add Employee" />
          </ListItemButton>

          <ListItemButton selected={page === "verify"} onClick={() => setPage("verify")}>
            <ListItemIcon><VerifiedUserIcon /></ListItemIcon>
            <ListItemText primary="Verify Employee" />
          </ListItemButton>
        </List>
      </Drawer>

      <Box component="main" className="main-content" sx={{ mt: "64px", ml: open ? "240px" : 0, p: 3 }}>
        {page === "add" ? <AddEmployee /> : <VerifyEmployee />}
      </Box>
    </Box>
  );
}


