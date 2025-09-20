import React, { useState } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  Box,
  IconButton,
  useTheme,
  useMediaQuery,
  Drawer,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Divider,
  Chip
} from '@mui/material';
import {
  Menu as MenuIcon,
  Dashboard,
  Build,
  Code,
  Brightness4,
  Brightness7,
  Settings,
  Bolt,
  IntegrationInstructions,
  AutoAwesome,
  GitHub,
  Analytics
} from '@mui/icons-material';

const EnhancedNavbar = ({ onThemeToggle, darkMode }) => {
  const theme = useTheme();
  const navigate = useNavigate();
  const location = useLocation();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const [mobileOpen, setMobileOpen] = useState(false);

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const menuItems = [
    { text: 'Dashboard', icon: <Dashboard />, path: '/' },
    { text: 'Platform Builder', icon: <Build />, path: '/builder' },
    { text: 'API Tester', icon: <Code />, path: '/tester' },
    { text: 'Review & Generate', icon: <IntegrationInstructions />, path: '/review' },
    { text: 'Test Navigation', icon: <AutoAwesome />, path: '/test-nav' },
  ];

  const drawer = (
    <Box sx={{ width: 250, background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)', height: '100%' }}>
      <Box sx={{ p: 3, textAlign: 'center', borderBottom: '1px solid rgba(255,255,255,0.1)' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', mb: 2 }}>
          <Bolt sx={{ fontSize: 32, color: theme.palette.primary.main, mr: 1 }} />
          <Typography variant="h5" sx={{ fontWeight: 'bold', background: `linear-gradient(45deg, ${theme.palette.primary.main} 30%, ${theme.palette.primary.light} 90%)`, backgroundClip: 'text', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
            Universal Builder
          </Typography>
        </Box>
        <Chip 
          label="v2.0" 
          size="small" 
          sx={{ 
            backgroundColor: `${theme.palette.primary.main}20`, 
            color: theme.palette.primary.main,
            border: `1px solid ${theme.palette.primary.main}40`
          }} 
        />
      </Box>
      <List sx={{ pt: 2 }}>
        {menuItems.map((item) => (
          <ListItem 
            button 
            key={item.text} 
            onClick={() => {
              navigate(item.path);
              setMobileOpen(false);
            }}
            sx={{ 
              py: 2,
              mx: 2,
              mb: 1,
              borderRadius: 2,
              backgroundColor: location.pathname === item.path ? `${theme.palette.primary.main}20` : 'transparent',
              border: location.pathname === item.path ? `1px solid ${theme.palette.primary.main}40` : '1px solid transparent',
              '&:hover': {
                backgroundColor: `${theme.palette.primary.main}20`,
                border: `1px solid ${theme.palette.primary.main}40`
              }
            }}
          >
            <ListItemIcon sx={{ color: theme.palette.primary.main, minWidth: 40 }}>
              {item.icon}
            </ListItemIcon>
            <ListItemText 
              primary={item.text}
              primaryTypographyProps={{ 
                fontWeight: 500,
                color: 'white'
              }}
            />
          </ListItem>
        ))}
      </List>
      <Divider sx={{ backgroundColor: 'rgba(255,255,255,0.1)', mx: 2 }} />
      <List>
        <ListItem 
          button 
          sx={{ 
            py: 2,
            mx: 2,
            mt: 1,
            borderRadius: 2,
            '&:hover': {
              backgroundColor: 'rgba(34, 197, 94, 0.1)',
              border: '1px solid rgba(34, 197, 94, 0.3)'
            }
          }}
        >
          <ListItemIcon sx={{ color: '#22c55e', minWidth: 40 }}>
            <Settings />
          </ListItemIcon>
          <ListItemText 
            primary="Settings"
            primaryTypographyProps={{ 
              fontWeight: 500,
              color: 'white'
            }}
          />
        </ListItem>
      </List>
    </Box>
  );

  return (
    <>
      <AppBar 
        position="static" 
        elevation={0}
        sx={{
          background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)',
          borderBottom: '1px solid rgba(255,255,255,0.1)',
          backdropFilter: 'blur(10px)'
        }}
      >
        <Toolbar sx={{ justifyContent: 'space-between', py: 1 }}>
          <Box sx={{ display: 'flex', alignItems: 'center' }}>
            {isMobile && (
              <IconButton
                color="inherit"
                aria-label="open drawer"
                edge="start"
                onClick={handleDrawerToggle}
                sx={{ mr: 2, color: theme.palette.primary.main }}
              >
                <MenuIcon />
              </IconButton>
            )}
            
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
              <Box sx={{ display: 'flex', alignItems: 'center' }}>
                <Bolt sx={{ fontSize: 32, color: theme.palette.primary.main, mr: 1 }} />
                <Typography 
                  variant="h5" 
                  component="div" 
                  sx={{ 
                    fontWeight: 'bold',
                    background: `linear-gradient(45deg, ${theme.palette.primary.main} 30%, ${theme.palette.primary.light} 90%)`,
                    backgroundClip: 'text',
                    WebkitBackgroundClip: 'text',
                    WebkitTextFillColor: 'transparent',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 1
                  }}
                >
                  Universal Platform Builder
                </Typography>
              </Box>
              
              <Chip 
                label="v2.0" 
                size="small" 
                sx={{ 
                  backgroundColor: `${theme.palette.primary.main}20`, 
                  color: theme.palette.primary.main,
                  border: `1px solid ${theme.palette.primary.main}40`,
                  fontWeight: 600
                }} 
              />
            </Box>
          </Box>

          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            {!isMobile && (
              <>
                <Button 
                  color="inherit" 
                  startIcon={<Dashboard />}
                  onClick={() => navigate('/')}
                  sx={{ 
                    textTransform: 'none',
                    fontWeight: 500,
                    color: 'white',
                    backgroundColor: location.pathname === '/' ? `${theme.palette.primary.main}20` : 'transparent',
                    border: location.pathname === '/' ? `1px solid ${theme.palette.primary.main}40` : '1px solid transparent',
                    '&:hover': { 
                      backgroundColor: `${theme.palette.primary.main}20`,
                      border: `1px solid ${theme.palette.primary.main}40`
                    }
                  }}
                >
                  Dashboard
                </Button>
                <Button 
                  color="inherit" 
                  startIcon={<Analytics />}
                  onClick={() => navigate('/analytics')}
                  sx={{ 
                    textTransform: 'none',
                    fontWeight: 500,
                    color: 'white',
                    backgroundColor: location.pathname === '/analytics' ? `${theme.palette.primary.main}20` : 'transparent',
                    border: location.pathname === '/analytics' ? `1px solid ${theme.palette.primary.main}40` : '1px solid transparent',
                    '&:hover': { 
                      backgroundColor: `${theme.palette.primary.main}20`,
                      border: `1px solid ${theme.palette.primary.main}40`
                    }
                  }}
                >
                  Analytics
                </Button>
                <Button 
                  color="inherit" 
                  startIcon={<Build />}
                  onClick={() => navigate('/builder')}
                  sx={{ 
                    textTransform: 'none',
                    fontWeight: 500,
                    color: 'white',
                    backgroundColor: location.pathname === '/builder' ? `${theme.palette.primary.main}20` : 'transparent',
                    border: location.pathname === '/builder' ? `1px solid ${theme.palette.primary.main}40` : '1px solid transparent',
                    '&:hover': { 
                      backgroundColor: `${theme.palette.primary.main}20`,
                      border: `1px solid ${theme.palette.primary.main}40`
                    }
                  }}
                >
                  Builder
                </Button>
                <Button 
                  color="inherit" 
                  startIcon={<Code />}
                  onClick={() => navigate('/tester')}
                  sx={{ 
                    textTransform: 'none',
                    fontWeight: 500,
                    color: 'white',
                    backgroundColor: location.pathname === '/tester' ? `${theme.palette.primary.main}20` : 'transparent',
                    border: location.pathname === '/tester' ? `1px solid ${theme.palette.primary.main}40` : '1px solid transparent',
                    '&:hover': { 
                      backgroundColor: `${theme.palette.primary.main}20`,
                      border: `1px solid ${theme.palette.primary.main}40`
                    }
                  }}
                >
                  API Tester
                </Button>
              </>
            )}
            
            <IconButton 
              color="inherit" 
              onClick={onThemeToggle}
              sx={{ 
                backgroundColor: 'rgba(34, 197, 94, 0.1)',
                border: '1px solid rgba(34, 197, 94, 0.3)',
                color: '#22c55e',
                '&:hover': { 
                  backgroundColor: 'rgba(34, 197, 94, 0.2)',
                  transform: 'scale(1.05)'
                }
              }}
            >
              {darkMode ? <Brightness7 /> : <Brightness4 />}
            </IconButton>
            
            <Button
              variant="outlined"
              startIcon={<GitHub />}
              sx={{ 
                borderColor: '#22c55e',
                color: '#22c55e',
                textTransform: 'none',
                fontWeight: 600,
                '&:hover': {
                  backgroundColor: 'rgba(34, 197, 94, 0.1)',
                  borderColor: '#4ade80',
                  transform: 'translateY(-1px)'
                }
              }}
            >
              GitHub
            </Button>
            
            <Button
              variant="contained"
              startIcon={<IntegrationInstructions />}
              sx={{
                background: 'linear-gradient(135deg, #22c55e 0%, #16a34a 100%)',
                color: 'white',
                textTransform: 'none',
                fontWeight: 600,
                px: 3,
                '&:hover': {
                  background: 'linear-gradient(135deg, #16a34a 0%, #15803d 100%)',
                  transform: 'translateY(-2px)',
                  boxShadow: '0 8px 25px rgba(34, 197, 94, 0.3)'
                }
              }}
            >
              Get Started
            </Button>
          </Box>
        </Toolbar>
      </AppBar>

      <Drawer
        variant="temporary"
        open={mobileOpen}
        onClose={handleDrawerToggle}
        ModalProps={{ keepMounted: true }}
        sx={{
          display: { xs: 'block', md: 'none' },
          '& .MuiDrawer-paper': { 
            boxSizing: 'border-box', 
            width: 280,
            background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)',
            color: 'white',
            borderRight: '1px solid rgba(255,255,255,0.1)'
          },
        }}
      >
        {drawer}
      </Drawer>
    </>
  );
};

export default EnhancedNavbar; 